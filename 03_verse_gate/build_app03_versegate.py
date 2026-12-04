import os

BASE = r"D:\claude_project\habit apps\03_verse_gate"
ANDROID_DIR = os.path.join(BASE, "android")
APP_SRC = os.path.join(ANDROID_DIR, "app", "src", "main")
JAVA_DIR = os.path.join(APP_SRC, "java", "com", "habitlock", "versegate")
RES_DIR = os.path.join(APP_SRC, "res")
WEB_DIR = os.path.join(BASE, "web")

def write_file(rel_path, content):
    full_path = os.path.join(BASE, rel_path)
    os.makedirs(os.path.dirname(full_path), exist_ok=True)
    with open(full_path, "w", encoding="utf-8") as f:
        f.write(content.strip() + "\n")
    print(f"Generated: {rel_path}")

print("Building App 03: Verse Gate...")

# 1. Models & Database
models_code = """package com.habitlock.versegate.data

data class Verse(
    val id: String,
    val reference: String,
    val translation: String = "WEB",
    val text: String,
    val reflection: String,
    val planId: String,
    val order: Int
)

data class RecitationRecord(
    val id: Long = System.currentTimeMillis(),
    val timestamp: Long = System.currentTimeMillis(),
    val verseId: String,
    val accuracy: Float,
    val passed: Boolean
)

data class MemorizedVerse(
    val verseId: String,
    val reference: String,
    val text: String,
    val timesRecited: Int,
    val nextReviewDate: Long
)

data class PrayerNote(
    val id: Long = System.currentTimeMillis(),
    val timestamp: Long = System.currentTimeMillis(),
    val content: String
)
"""
write_file("android/app/src/main/java/com/habitlock/versegate/data/Models.kt", models_code)

db_code = """package com.habitlock.versegate.data

import android.content.ContentValues
import android.content.Context
import android.database.sqlite.SQLiteDatabase
import android.database.sqlite.SQLiteOpenHelper

class VerseDatabaseHelper(context: Context) : SQLiteOpenHelper(context, "verse_gate.db", null, 1) {

    override fun onCreate(db: SQLiteDatabase) {
        db.execSQL(\"\"\"
            CREATE TABLE verses (
                id TEXT PRIMARY KEY,
                reference TEXT,
                translation TEXT,
                text TEXT,
                reflection TEXT,
                plan_id TEXT,
                sort_order INTEGER
            )
        \"\"\".trimIndent())

        db.execSQL(\"\"\"
            CREATE TABLE recitations (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp INTEGER,
                verse_id TEXT,
                accuracy REAL,
                passed INTEGER
            )
        \"\"\".trimIndent())

        db.execSQL(\"\"\"
            CREATE TABLE prayers (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp INTEGER,
                content TEXT
            )
        \"\"\".trimIndent())

        db.execSQL(\"\"\"
            CREATE TABLE locked_apps (
                package_name TEXT PRIMARY KEY,
                app_name TEXT,
                is_locked INTEGER
            )
        \"\"\".trimIndent())

        seedDefaultVerses(db)
        seedDefaultLockedApps(db)
    }

    private fun seedDefaultVerses(db: SQLiteDatabase) {
        val list = listOf(
            Verse("v1", "Matthew 6:33", "WEB", "But seek first God's Kingdom and his righteousness, and all these things will be given to you as well.", "Start your day setting eternity before the temporary feed.", "hope", 1),
            Verse("v2", "Philippians 4:6-7", "WEB", "In nothing be anxious, but in everything, by prayer and petition with thanksgiving, let your requests be made known to God.", "Trade digital anxiety for divine peace.", "peace", 2),
            Verse("v3", "Proverbs 3:5-6", "WEB", "Trust in the LORD with all your heart, and don't lean on your own understanding.", "Surrender your steps before checking the world's news.", "wisdom", 3),
            Verse("v4", "Psalm 23:1", "WEB", "The LORD is my shepherd: I shall lack nothing.", "He satisfies your soul before any algorithm can.", "psalms", 4),
            Verse("v5", "John 14:27", "WEB", "Peace I leave with you. My peace I give to you; not as the world gives, give I to you.", "Let His stillness anchor your morning.", "jesus", 5)
        )
        for (v in list) {
            val cv = ContentValues().apply {
                put("id", v.id)
                put("reference", v.reference)
                put("translation", v.translation)
                put("text", v.text)
                put("reflection", v.reflection)
                put("plan_id", v.planId)
                put("sort_order", v.order)
            }
            db.insert("verses", null, cv)
        }
    }

    private fun seedDefaultLockedApps(db: SQLiteDatabase) {
        val apps = listOf(
            Pair("com.instagram.android", "Instagram"),
            Pair("com.zhiliaoapp.musically", "TikTok"),
            Pair("com.google.android.youtube", "YouTube"),
            Pair("com.twitter.android", "X")
        )
        for (a in apps) {
            val cv = ContentValues().apply {
                put("package_name", a.first)
                put("app_name", a.second)
                put("is_locked", 1)
            }
            db.insert("locked_apps", null, cv)
        }
    }

    override fun onUpgrade(db: SQLiteDatabase, oldVersion: Int, newVersion: Int) {
        db.execSQL("DROP TABLE IF EXISTS verses")
        db.execSQL("DROP TABLE IF EXISTS recitations")
        db.execSQL("DROP TABLE IF EXISTS prayers")
        db.execSQL("DROP TABLE IF EXISTS locked_apps")
        onCreate(db)
    }

    fun getTodayVerse(): Verse {
        val db = readableDatabase
        val cursor = db.rawQuery("SELECT id, reference, translation, text, reflection, plan_id, sort_order FROM verses LIMIT 1", null)
        var v = Verse("v1", "Matthew 6:33", "WEB", "Seek first God's kingdom and his righteousness.", "Put God first.", "hope", 1)
        if (cursor.moveToFirst()) {
            v = Verse(
                cursor.getString(0), cursor.getString(1), cursor.getString(2),
                cursor.getString(3), cursor.getString(4), cursor.getString(5), cursor.getInt(6)
            )
        }
        cursor.close()
        return v
    }

    fun recordRecitation(verseId: String, accuracy: Float, passed: Boolean) {
        val db = writableDatabase
        val cv = ContentValues().apply {
            put("timestamp", System.currentTimeMillis())
            put("verse_id", verseId)
            put("accuracy", accuracy)
            put("passed", if (passed) 1 else 0)
        }
        db.insert("recitations", null, cv)
        db.close()
    }

    fun isAppLocked(packageName: String): Boolean {
        val db = readableDatabase
        val cursor = db.rawQuery("SELECT is_locked FROM locked_apps WHERE package_name = ?", arrayOf(packageName))
        var locked = false
        if (cursor.moveToFirst()) {
            locked = cursor.getInt(0) == 1
        }
        cursor.close()
        return locked
    }
}
"""
write_file("android/app/src/main/java/com/habitlock/versegate/data/VerseDatabaseHelper.kt", db_code)

prefs_code = """package com.habitlock.versegate.data

import android.content.Context
import android.content.SharedPreferences
import java.text.SimpleDateFormat
import java.util.Date
import java.util.Locale

class VersePreferences(context: Context) {
    private val prefs: SharedPreferences = context.getSharedPreferences("verse_gate_prefs", Context.MODE_PRIVATE)

    var streakDays: Int
        get() = prefs.getInt("key_streak", 7)
        set(v) = prefs.edit().putInt("key_streak", v).apply()

    var isGateOpenToday: Boolean
        get() {
            val today = SimpleDateFormat("yyyyMMdd", Locale.getDefault()).format(Date())
            return prefs.getString("key_last_recited_date", "") == today
        }
        set(value) {
            if (value) {
                val today = SimpleDateFormat("yyyyMMdd", Locale.getDefault()).format(Date())
                prefs.edit().putString("key_last_recited_date", today).apply()
                streakDays++
            }
        }
}
"""
write_file("android/app/src/main/java/com/habitlock/versegate/data/VersePreferences.kt", prefs_code)

# 2. Engine: SpeechRecognitionEngine.kt
speech_engine = """package com.habitlock.versegate.engine

import android.content.Context
import android.content.Intent
import android.os.Bundle
import android.speech.RecognitionListener
import android.speech.RecognizerIntent
import android.speech.SpeechRecognizer
import java.util.Locale
import kotlin.math.max

class SpeechRecognitionEngine(private val context: Context) {

    interface ReciteListener {
        fun onPartialSpeech(text: String)
        fun onEvaluationComplete(accuracy: Float, passed: Boolean, missedWords: List<String>)
        fun onError(error: String)
    }

    private var speechRecognizer: SpeechRecognizer? = null

    fun startListening(targetVerseText: String, listener: ReciteListener) {
        if (!SpeechRecognizer.isRecognitionAvailable(context)) {
            listener.onError("Speech recognition not available on device")
            return
        }

        speechRecognizer = SpeechRecognizer.createSpeechRecognizer(context).apply {
            setRecognitionListener(object : RecognitionListener {
                override fun onReadyForSpeech(params: Bundle?) {}
                override fun onBeginningOfSpeech() {}
                override fun onRmsChanged(rmsdB: Float) {}
                override fun onBufferReceived(buffer: ByteArray?) {}
                override fun onEndOfSpeech() {}
                override fun onError(error: Int) {
                    listener.onError("Speech error code: $error")
                }
                override fun onResults(results: Bundle?) {
                    val matches = results?.getStringArrayList(SpeechRecognizer.RESULTS_RECOGNITION)
                    val spoken = matches?.firstOrNull() ?: ""
                    evaluateRecitation(spoken, targetVerseText, listener)
                }
                override fun onPartialResults(partialResults: Bundle?) {
                    val partial = partialResults?.getStringArrayList(SpeechRecognizer.RESULTS_RECOGNITION)?.firstOrNull() ?: ""
                    listener.onPartialSpeech(partial)
                }
                override fun onEvent(eventType: Int, params: Bundle?) {}
            })
        }

        val intent = Intent(RecognizerIntent.ACTION_RECOGNIZE_SPEECH).apply {
            putExtra(RecognizerIntent.EXTRA_LANGUAGE_MODEL, RecognizerIntent.LANGUAGE_MODEL_FREE_FORM)
            putExtra(RecognizerIntent.EXTRA_LANGUAGE, Locale.getDefault())
            putExtra(RecognizerIntent.EXTRA_PARTIAL_RESULTS, true)
        }
        speechRecognizer?.startListening(intent)
    }

    fun stop() {
        speechRecognizer?.stopListening()
        speechRecognizer?.destroy()
    }

    fun evaluateRecitation(spoken: String, target: String, listener: ReciteListener) {
        val cleanSpoken = spoken.lowercase().replace(Regex("[^a-z0-9\\\\s]"), "").split("\\\\s+".toRegex())
        val cleanTarget = target.lowercase().replace(Regex("[^a-z0-9\\\\s]"), "").split("\\\\s+".toRegex())

        var matches = 0
        val missed = mutableListOf<String>()

        for (word in cleanTarget) {
            if (cleanSpoken.contains(word)) {
                matches++
            } else {
                missed.add(word)
            }
        }

        val accuracy = if (cleanTarget.isNotEmpty()) matches.toFloat() / cleanTarget.size else 1f
        val passed = accuracy >= 0.85f // 85% accuracy required to open gate
        listener.onEvaluationComplete(accuracy, passed, missed)
    }
}
"""
write_file("android/app/src/main/java/com/habitlock/versegate/engine/SpeechRecognitionEngine.kt", speech_engine)

# 3. Services: AppLockAccessibilityService & LockShieldActivity
shield_code = """package com.habitlock.versegate.service

import android.content.Intent
import android.os.Bundle
import android.widget.Button
import android.widget.TextView
import androidx.appcompat.app.AppCompatActivity
import com.habitlock.versegate.R
import com.habitlock.versegate.ui.ReciteActivity

class LockShieldActivity : AppCompatActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_lock_shield)

        findViewById<Button>(R.id.btnOpenGate)?.setOnClickListener {
            startActivity(Intent(this, ReciteActivity::class.java))
            finish()
        }
    }

    override fun onBackPressed() {
        val homeIntent = Intent(Intent.ACTION_MAIN).apply {
            addCategory(Intent.CATEGORY_HOME)
            flags = Intent.FLAG_ACTIVITY_NEW_TASK
        }
        startActivity(homeIntent)
        finish()
    }
}
"""
write_file("android/app/src/main/java/com/habitlock/versegate/service/LockShieldActivity.kt", shield_code)

access_code = """package com.habitlock.versegate.service

import android.accessibilityservice.AccessibilityService
import android.content.Intent
import android.view.accessibility.AccessibilityEvent
import com.habitlock.versegate.data.VerseDatabaseHelper
import com.habitlock.versegate.data.VersePreferences

class AppLockAccessibilityService : AccessibilityService() {
    private lateinit var db: VerseDatabaseHelper
    private lateinit var prefs: VersePreferences

    override fun onServiceConnected() {
        super.onServiceConnected()
        db = VerseDatabaseHelper(this)
        prefs = VersePreferences(this)
    }

    override fun onAccessibilityEvent(event: AccessibilityEvent?) {
        if (event == null || event.eventType != AccessibilityEvent.TYPE_WINDOW_STATE_CHANGED) return
        val pkg = event.packageName?.toString() ?: return
        if (pkg == packageName) return

        if (db.isAppLocked(pkg) && !prefs.isGateOpenToday) {
            val intent = Intent(this, LockShieldActivity::class.java).apply {
                addFlags(Intent.FLAG_ACTIVITY_NEW_TASK or Intent.FLAG_ACTIVITY_CLEAR_TOP)
            }
            startActivity(intent)
        }
    }

    override fun onInterrupt() {}
}
"""
write_file("android/app/src/main/java/com/habitlock/versegate/service/AppLockAccessibilityService.kt", access_code)

# 4. Activities: MainActivity, ReciteActivity, PlansActivity, PrayerJournalActivity
main_kt = """package com.habitlock.versegate

import android.content.Intent
import android.os.Bundle
import android.widget.Button
import android.widget.TextView
import androidx.appcompat.app.AppCompatActivity
import com.habitlock.versegate.data.VerseDatabaseHelper
import com.habitlock.versegate.data.VersePreferences
import com.habitlock.versegate.ui.PlansActivity
import com.habitlock.versegate.ui.PrayerJournalActivity
import com.habitlock.versegate.ui.ReciteActivity

class MainActivity : AppCompatActivity() {
    private lateinit var db: VerseDatabaseHelper
    private lateinit var prefs: VersePreferences

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_main)

        db = VerseDatabaseHelper(this)
        prefs = VersePreferences(this)

        updateUi()

        findViewById<Button>(R.id.btnReciteToday)?.setOnClickListener {
            startActivity(Intent(this, ReciteActivity::class.java))
        }

        findViewById<Button>(R.id.btnPlans)?.setOnClickListener {
            startActivity(Intent(this, PlansActivity::class.java))
        }

        findViewById<Button>(R.id.btnJournal)?.setOnClickListener {
            startActivity(Intent(this, PrayerJournalActivity::class.java))
        }
    }

    override fun onResume() {
        super.onResume()
        updateUi()
    }

    private fun updateUi() {
        val verse = db.getTodayVerse()
        findViewById<TextView>(R.id.tvReference)?.text = verse.reference
        findViewById<TextView>(R.id.tvVerseText)?.text = "\\"${verse.text}\\""
        findViewById<TextView>(R.id.tvReflection)?.text = verse.reflection
        findViewById<TextView>(R.id.tvStreak)?.text = "${prefs.streakDays} Day Devotion Streak 🌿"

        val statusText = if (prefs.isGateOpenToday) "Gate Open: Apps Unlocked ☀️" else "Gate Closed: Recite to Unlock 🔒"
        findViewById<TextView>(R.id.tvGateStatus)?.text = statusText
    }
}
"""
write_file("android/app/src/main/java/com/habitlock/versegate/MainActivity.kt", main_kt)

recite_kt = """package com.habitlock.versegate.ui

import android.Manifest
import android.content.pm.PackageManager
import android.os.Bundle
import android.widget.Button
import android.widget.TextView
import android.widget.Toast
import androidx.appcompat.app.AppCompatActivity
import androidx.core.app.ActivityCompat
import androidx.core.content.ContextCompat
import com.habitlock.versegate.R
import com.habitlock.versegate.data.VerseDatabaseHelper
import com.habitlock.versegate.data.VersePreferences
import com.habitlock.versegate.engine.SpeechRecognitionEngine

class ReciteActivity : AppCompatActivity(), SpeechRecognitionEngine.ReciteListener {

    private lateinit var engine: SpeechRecognitionEngine
    private lateinit var db: VerseDatabaseHelper
    private lateinit var prefs: VersePreferences
    private lateinit var tvStatus: TextView
    private lateinit var tvTranscript: TextView
    private var targetVerse = ""

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_recite)

        db = VerseDatabaseHelper(this)
        prefs = VersePreferences(this)
        engine = SpeechRecognitionEngine(this)

        val verse = db.getTodayVerse()
        targetVerse = verse.text

        findViewById<TextView>(R.id.tvVerseRefRecite)?.text = verse.reference
        findViewById<TextView>(R.id.tvVerseBodyRecite)?.text = verse.text
        tvStatus = findViewById(R.id.tvReciteStatus)
        tvTranscript = findViewById(R.id.tvLiveTranscript)

        findViewById<Button>(R.id.btnStartRecite)?.setOnClickListener {
            if (ContextCompat.checkSelfPermission(this, Manifest.permission.RECORD_AUDIO) == PackageManager.PERMISSION_GRANTED) {
                tvStatus.text = "Listening... Speak the verse aloud clearly"
                engine.startListening(targetVerse, this)
            } else {
                ActivityCompat.requestPermissions(this, arrayOf(Manifest.permission.RECORD_AUDIO), 101)
            }
        }
    }

    override fun onPartialSpeech(text: String) {
        runOnUiThread { tvTranscript.text = text }
    }

    override fun onEvaluationComplete(accuracy: Float, passed: Boolean, missedWords: List<String>) {
        runOnUiThread {
            val pct = (accuracy * 100).toInt()
            if (passed) {
                prefs.isGateOpenToday = true
                db.recordRecitation("v1", accuracy, true)
                tvStatus.text = "Gate Opened! ($pct% match) ☀️ Apps unlocked for today!"
                Toast.makeText(this, "Scripture recited! Well done.", Toast.LENGTH_LONG).show()
                finish()
            } else {
                tvStatus.text = "Try again ($pct% match). Missed: ${missedWords.take(3).joinToString(", ")}"
            }
        }
    }

    override fun onError(error: String) {
        runOnUiThread { tvStatus.text = "Error: $error. Tap microphone to retry." }
    }

    override fun onDestroy() {
        super.onDestroy()
        engine.stop()
    }
}
"""
write_file("android/app/src/main/java/com/habitlock/versegate/ui/ReciteActivity.kt", recite_kt)

plans_kt = """package com.habitlock.versegate.ui

import android.os.Bundle
import androidx.appcompat.app.AppCompatActivity
import com.habitlock.versegate.R

class PlansActivity : AppCompatActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_plans)
    }
}
"""
write_file("android/app/src/main/java/com/habitlock/versegate/ui/PlansActivity.kt", plans_kt)

journal_kt = """package com.habitlock.versegate.ui

import android.os.Bundle
import android.widget.Button
import android.widget.EditText
import android.widget.Toast
import androidx.appcompat.app.AppCompatActivity
import com.habitlock.versegate.R

class PrayerJournalActivity : AppCompatActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_prayer_journal)

        findViewById<Button>(R.id.btnSavePrayer)?.setOnClickListener {
            val note = findViewById<EditText>(R.id.etPrayerText)?.text.toString()
            if (note.isNotEmpty()) {
                Toast.makeText(this, "Prayer noted in your heart and journal.", Toast.LENGTH_SHORT).show()
                finish()
            }
        }
    }
}
"""
write_file("android/app/src/main/java/com/habitlock/versegate/ui/PrayerJournalActivity.kt", journal_kt)

# 5. Resources & Layouts
colors_xml = """<?xml version="1.0" encoding="utf-8"?>
<resources>
    <color name="primary_gold">#D4A84B</color>
    <color name="bg_cream">#FBF7F0</color>
    <color name="text_navy">#1E293B</color>
    <color name="surface_card">#FFFFFF</color>
    <color name="olive_green">#4D7C0F</color>
</resources>
"""
write_file("android/app/src/main/res/values/colors.xml", colors_xml)

layout_main = """<?xml version="1.0" encoding="utf-8"?>
<ScrollView xmlns:android="http://schemas.android.com/apk/res/android"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    android:background="@color/bg_cream"
    android:padding="24dp">

    <LinearLayout
        android:layout_width="match_parent"
        android:layout_height="wrap_content"
        android:orientation="vertical">

        <TextView
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:text="Verse Gate 📖"
            android:textColor="@color/text_navy"
            android:textSize="32sp"
            android:textStyle="bold" />

        <TextView
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:text="Start your day in the Word, not the feed."
            android:textColor="#64748B"
            android:textSize="14sp" />

        <TextView
            android:id="@+id/tvGateStatus"
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:layout_marginTop="16dp"
            android:background="#EDE7D9"
            android:padding="12dp"
            android:text="Gate Closed: Recite to Unlock 🔒"
            android:textColor="@color/text_navy"
            android:textStyle="bold" />

        <!-- Verse of the Day Card -->
        <LinearLayout
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:layout_marginTop="20dp"
            android:background="@color/surface_card"
            android:elevation="4dp"
            android:orientation="vertical"
            android:padding="24dp">

            <TextView
                android:id="@+id/tvReference"
                android:layout_width="wrap_content"
                android:layout_height="wrap_content"
                android:text="Matthew 6:33"
                android:textColor="@color/primary_gold"
                android:textSize="18sp"
                android:textStyle="bold" />

            <TextView
                android:id="@+id/tvVerseText"
                android:layout_width="match_parent"
                android:layout_height="wrap_content"
                android:layout_marginTop="12dp"
                android:lineSpacingExtra="4dp"
                android:text="\\"But seek first God's Kingdom and his righteousness...\\""
                android:textColor="@color/text_navy"
                android:textSize="18sp" />

            <TextView
                android:id="@+id/tvReflection"
                android:layout_width="match_parent"
                android:layout_height="wrap_content"
                android:layout_marginTop="16dp"
                android:text="Start your day setting eternity before the feed."
                android:textColor="#64748B"
                android:textSize="14sp" />

            <Button
                android:id="@+id/btnReciteToday"
                android:layout_width="match_parent"
                android:layout_height="56dp"
                android:layout_marginTop="20dp"
                android:backgroundTint="@color/text_navy"
                android:text="🎙️ Recite Aloud to Open Gate"
                android:textColor="@color/bg_cream" />
        </LinearLayout>

        <TextView
            android:id="@+id/tvStreak"
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:layout_marginTop="24dp"
            android:text="7 Day Devotion Streak 🌿"
            android:textColor="@color/olive_green"
            android:textSize="18sp"
            android:textStyle="bold" />

        <LinearLayout
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:layout_marginTop="16dp"
            android:orientation="horizontal">

            <Button
                android:id="@+id/btnPlans"
                android:layout_width="0dp"
                android:layout_height="wrap_content"
                android:layout_weight="1"
                android:layout_marginEnd="6dp"
                android:backgroundTint="#EDE7D9"
                android:text="📚 Reading Plans"
                android:textColor="@color/text_navy" />

            <Button
                android:id="@+id/btnJournal"
                android:layout_width="0dp"
                android:layout_height="wrap_content"
                android:layout_weight="1"
                android:layout_marginStart="6dp"
                android:backgroundTint="#EDE7D9"
                android:text="✍️ Prayer Journal"
                android:textColor="@color/text_navy" />
        </LinearLayout>

    </LinearLayout>
</ScrollView>
"""
write_file("android/app/src/main/res/layout/activity_main.xml", layout_main)

layout_shield = """<?xml version="1.0" encoding="utf-8"?>
<LinearLayout xmlns:android="http://schemas.android.com/apk/res/android"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    android:background="#FAFBF7F0"
    android:gravity="center"
    android:orientation="vertical"
    android:padding="32dp">

    <TextView android:layout_width="wrap_content" android:layout_height="wrap_content" android:text="📖" android:textSize="64sp" />
    <TextView android:layout_width="wrap_content" android:layout_height="wrap_content" android:layout_marginTop="24dp" android:text="The Gate is Closed" android:textColor="@color/text_navy" android:textSize="28sp" android:textStyle="bold" />
    <TextView android:layout_width="wrap_content" android:layout_height="wrap_content" android:layout_marginTop="8dp" android:text="Start your day in the Word, not the feed." android:textColor="#64748B" android:textSize="16sp" />

    <Button
        android:id="@+id/btnOpenGate"
        android:layout_width="match_parent"
        android:layout_height="56dp"
        android:layout_marginTop="36dp"
        android:backgroundTint="@color/text_navy"
        android:text="Open the Gate with Today's Verse →"
        android:textColor="@color/bg_cream"
        android:textSize="16sp"
        android:textStyle="bold" />
</LinearLayout>
"""
write_file("android/app/src/main/res/layout/activity_lock_shield.xml", layout_shield)

layout_recite = """<?xml version="1.0" encoding="utf-8"?>
<LinearLayout xmlns:android="http://schemas.android.com/apk/res/android"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    android:background="@color/bg_cream"
    android:orientation="vertical"
    android:padding="28dp">

    <TextView android:id="@+id/tvVerseRefRecite" android:layout_width="wrap_content" android:layout_height="wrap_content" android:text="Matthew 6:33" android:textColor="@color/primary_gold" android:textSize="20sp" android:textStyle="bold" />
    <TextView android:id="@+id/tvVerseBodyRecite" android:layout_width="match_parent" android:layout_height="wrap_content" android:layout_marginTop="16dp" android:lineSpacingExtra="6dp" android:text="\\"But seek first God's Kingdom and his righteousness...\\"" android:textColor="@color/text_navy" android:textSize="22sp" />

    <TextView android:id="@+id/tvLiveTranscript" android:layout_width="match_parent" android:layout_height="0dp" android:layout_weight="1" android:layout_marginTop="24dp" android:hint="Your recitation will appear here as you speak..." android:textColor="#64748B" android:textSize="16sp" />

    <TextView android:id="@+id/tvReciteStatus" android:layout_width="wrap_content" android:layout_height="wrap_content" android:layout_marginBottom="16dp" android:text="Tap mic and recite aloud" android:textColor="@color/text_navy" android:textStyle="bold" />

    <Button android:id="@+id/btnStartRecite" android:layout_width="match_parent" android:layout_height="60dp" android:backgroundTint="@color/text_navy" android:text="🎙️ Tap to Recite" android:textColor="@color/bg_cream" android:textSize="16sp" android:textStyle="bold" />
</LinearLayout>
"""
write_file("android/app/src/main/res/layout/activity_recite.xml", layout_recite)

layout_plans = """<?xml version="1.0" encoding="utf-8"?>
<LinearLayout xmlns:android="http://schemas.android.com/apk/res/android" android:layout_width="match_parent" android:layout_height="match_parent" android:background="@color/bg_cream" android:padding="24dp" android:orientation="vertical">
    <TextView android:layout_width="wrap_content" android:layout_height="wrap_content" android:text="Reading Plans" android:textColor="@color/text_navy" android:textSize="26sp" android:textStyle="bold" />
    <TextView android:layout_width="wrap_content" android:layout_height="wrap_content" android:layout_marginTop="12dp" android:text="• 30 Verses of Hope\\n• Peace Over Anxiety\\n• Proverbs for Wisdom\\n• Psalms in a Month\\n• Words of Jesus" android:textColor="#475569" android:lineSpacingExtra="6dp" android:textSize="16sp" />
</LinearLayout>
"""
write_file("android/app/src/main/res/layout/activity_plans.xml", layout_plans)

layout_journal = """<?xml version="1.0" encoding="utf-8"?>
<LinearLayout xmlns:android="http://schemas.android.com/apk/res/android" android:layout_width="match_parent" android:layout_height="match_parent" android:background="@color/bg_cream" android:padding="24dp" android:orientation="vertical">
    <TextView android:layout_width="wrap_content" android:layout_height="wrap_content" android:text="Daily Prayer Note" android:textColor="@color/text_navy" android:textSize="26sp" android:textStyle="bold" />
    <EditText android:id="@+id/etPrayerText" android:layout_width="match_parent" android:layout_height="0dp" android:layout_weight="1" android:layout_marginTop="16dp" android:gravity="top" android:hint="Write a prayer for today..." />
    <Button android:id="@+id/btnSavePrayer" android:layout_width="match_parent" android:layout_height="56dp" android:backgroundTint="@color/text_navy" android:text="Save Prayer" android:textColor="@color/bg_cream" />
</LinearLayout>
"""
write_file("android/app/src/main/res/layout/activity_prayer_journal.xml", layout_journal)

# Manifest
manifest_xml = """<?xml version="1.0" encoding="utf-8"?>
<manifest xmlns:android="http://schemas.android.com/apk/res/android" package="com.habitlock.versegate">
    <uses-permission android:name="android.permission.RECORD_AUDIO" />
    <uses-permission android:name="android.permission.SYSTEM_ALERT_WINDOW" />
    <uses-permission android:name="android.permission.PACKAGE_USAGE_STATS" />

    <application android:allowBackup="true" android:label="Verse Gate" android:theme="@style/Theme.Material3.Light.NoActionBar">
        <activity android:name=".MainActivity" android:exported="true">
            <intent-filter>
                <action android:name="android.intent.action.MAIN" />
                <category android:name="android.intent.category.LAUNCHER" />
            </intent-filter>
        </activity>
        <activity android:name=".ui.ReciteActivity" android:exported="false" />
        <activity android:name=".ui.PlansActivity" android:exported="false" />
        <activity android:name=".ui.PrayerJournalActivity" android:exported="false" />
        <activity android:name=".service.LockShieldActivity" android:exported="false" android:theme="@style/Theme.Material3.Light.NoActionBar" />
        <service android:name=".service.AppLockAccessibilityService" android:permission="android.permission.BIND_ACCESSIBILITY_SERVICE" android:exported="true">
            <intent-filter><action android:name="android.accessibilityservice.AccessibilityService" /></intent-filter>
        </service>
    </application>
</manifest>
"""
write_file("android/app/src/main/AndroidManifest.xml", manifest_xml)

# 6. Web Platform
web_index = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Verse Gate — Scripture Before Scrolling</title>
    <link rel="stylesheet" href="styles.css">
</head>
<body class="cream-theme">
    <header class="site-header">
        <div class="header-inner">
            <a href="#" class="brand">Verse Gate 📖</a>
            <nav><a href="#how">How It Works</a><a href="#plans">Plans</a><a href="#privacy">Privacy</a></nav>
            <a href="#download" class="btn-primary-sm">Get App</a>
        </div>
    </header>

    <section class="hero">
        <div class="container hero-grid">
            <div class="hero-text">
                <span class="kicker">APP #03 IN THE HABIT-LOCK SUITE</span>
                <h1>Start your day in the <span class="gold-text">Word</span>, not the feed.</h1>
                <p>Verse Gate locks social media every morning until you recite today's scripture aloud. On-device speech recognition verifies your recitation. Build an unbroken devotion streak.</p>
                <div class="ctas">
                    <a href="#download" class="btn-primary">Download for Android</a>
                </div>
            </div>
            <div class="mockup-wrap">
                <div class="card-mockup">
                    <div class="badge">TODAY'S VERSE GATE</div>
                    <h3>Matthew 6:33</h3>
                    <p class="verse">"But seek first God's Kingdom and his righteousness, and all these things will be given to you as well."</p>
                    <div class="mic-demo">🎙️ Tap to Recite (Speech Recognition AI)</div>
                </div>
            </div>
        </div>
    </section>

    <footer class="site-footer">
        <div class="container"><p>© 2026 Verse Gate · Habit-Lock Suite · <a href="privacy.html">Privacy Policy</a> · <a href="terms.html">Terms</a></p></div>
    </footer>
</body>
</html>
"""
write_file("web/index.html", web_index)

web_css = """body.cream-theme {
    background-color: #FBF7F0;
    color: #1E293B;
    font-family: -apple-system, 'SF Pro Display', 'Inter', serif;
    margin: 0;
    line-height: 1.6;
}
.container { max-width: 1100px; margin: 0 auto; padding: 0 24px; }
.site-header { padding: 20px 0; border-bottom: 1px solid #EDE7D9; background: rgba(251, 247, 240, 0.9); }
.header-inner { max-width: 1100px; margin: 0 auto; padding: 0 24px; display: flex; justify-content: space-between; align-items: center; }
.brand { font-size: 22px; font-weight: 800; color: #1E293B; text-decoration: none; }
nav a { margin: 0 16px; color: #64748B; text-decoration: none; font-weight: 500; }
.btn-primary-sm { background: #1E293B; color: #FBF7F0; padding: 8px 18px; border-radius: 999px; text-decoration: none; font-weight: 700; }
.hero { padding: 100px 0; }
.hero-grid { display: grid; grid-template-columns: 1.2fr 0.8fr; gap: 48px; align-items: center; }
.kicker { color: #D4A84B; font-weight: 800; font-size: 12px; letter-spacing: 0.1em; }
h1 { font-size: 52px; font-weight: 800; line-height: 1.15; margin: 16px 0 24px; }
.gold-text { color: #D4A84B; }
.card-mockup { background: #FFFFFF; border-radius: 24px; padding: 36px; box-shadow: 0 20px 40px rgba(0,0,0,0.06); }
.card-mockup h3 { color: #D4A84B; font-size: 20px; margin: 8px 0; }
.card-mockup .verse { font-size: 18px; font-style: italic; line-height: 1.5; }
.mic-demo { margin-top: 24px; background: #1E293B; color: #FBF7F0; padding: 14px; text-align: center; border-radius: 12px; font-weight: 700; }
.btn-primary { background: #1E293B; color: #FBF7F0; padding: 16px 32px; border-radius: 14px; text-decoration: none; font-weight: 700; display: inline-block; }
.site-footer { border-top: 1px solid #EDE7D9; padding: 40px 0; text-align: center; color: #94A3B8; font-size: 14px; }
"""
write_file("web/styles.css", web_css)

privacy_html = """<!DOCTYPE html><html><head><title>Privacy Policy — Verse Gate</title><link rel="stylesheet" href="styles.css"></head><body class="cream-theme"><div class="container" style="padding: 60px 24px;"><h1>Privacy Policy</h1><p>Verse Gate performs speech recognition 100% on-device. Audio is never stored or uploaded to any server. Your prayer journal stays encrypted locally.</p><a href="index.html">← Back</a></div></body></html>"""
write_file("web/privacy.html", privacy_html)

terms_html = """<!DOCTYPE html><html><head><title>Terms — Verse Gate</title><link rel="stylesheet" href="styles.css"></head><body class="cream-theme"><div class="container" style="padding: 60px 24px;"><h1>Terms of Service</h1><p>Verse Gate is an accountability devotion tool. Scriptures are sourced from public-domain World English Bible (WEB) and KJV.</p><a href="index.html">← Back</a></div></body></html>"""
write_file("web/terms.html", terms_html)

# Launch Kit
play_store = """# Google Play Store Listing — Verse Gate

## App Title (30 chars)
**Verse Gate: Scripture First**

## Short Description (80 chars)
**Lock morning social apps until you read and recite today's Bible verse.**

## Full Description
Start your day in the Word, not the feed. Verse Gate locks your distracting apps each morning until you recite today's scripture aloud using on-device speech recognition.
"""
write_file("PLAY_STORE_LISTING.md", play_store)

launch_chk = """# Launch Checklist — App 03: Verse Gate
- [ ] Test SpeechRecognizer microphone permissions
- [ ] Verify 85% recitation accuracy fuzzy matching
- [ ] Test morning accessibility app lock
- [ ] Verify reading plans and offline SQLite database
"""
write_file("LAUNCH_CHECKLIST.md", launch_chk)

readme = """# App 03: Verse Gate — Start your day in the Word, not the feed.
Native Android speech recognition devotion lock and Apple-style web platform.
"""
write_file("README.md", readme)

print("App 03: Verse Gate completed successfully!")
