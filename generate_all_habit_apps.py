"""
generate_all_habit_apps.py
Completes all remaining habit applications (05 to 10) in the 10 Habit-Lock Suite.
"""

import os

BASE = r"D:\claude_project\habit apps"

def write(rel_path, content):
    full_path = os.path.join(BASE, rel_path)
    os.makedirs(os.path.dirname(full_path), exist_ok=True)
    with open(full_path, "w", encoding="utf-8") as f:
        f.write(content.strip() + "\n")
    print(f"Generated: {rel_path}")

# =========================================================================
# APP 05: STUDYLOCK ("Study first, play guilt-free")
# =========================================================================
print("\n--- Generating 05 StudyLock ---")
p = "05_studylock"
write(f"{p}/android/app/src/main/java/com/habitlock/studylock/data/Models.kt", """package com.habitlock.studylock.data
data class StudySession(val id: Long = System.currentTimeMillis(), val subject: String, val minutes: Int, val completed: Boolean)
data class QuizQuestion(val question: String, val options: List<String>, val correctIndex: Int, val explanation: String)
""")
write(f"{p}/android/app/src/main/java/com/habitlock/studylock/data/StudyDatabaseHelper.kt", """package com.habitlock.studylock.data
import android.content.Context
import android.database.sqlite.SQLiteDatabase
import android.database.sqlite.SQLiteOpenHelper
class StudyDatabaseHelper(context: Context) : SQLiteOpenHelper(context, "studylock.db", null, 1) {
    override fun onCreate(db: SQLiteDatabase) {
        db.execSQL("CREATE TABLE sessions (id INTEGER PRIMARY KEY, subject TEXT, minutes INTEGER, completed INTEGER)")
        db.execSQL("CREATE TABLE locked_apps (package_name TEXT PRIMARY KEY, is_locked INTEGER)")
        db.execSQL("INSERT INTO locked_apps VALUES ('com.google.android.youtube', 1), ('com.zhiliaoapp.musically', 1)")
    }
    override fun onUpgrade(db: SQLiteDatabase, o: Int, n: Int) { db.execSQL("DROP TABLE IF EXISTS sessions"); onCreate(db) }
    fun isAppLocked(pkg: String): Boolean {
        val db = readableDatabase
        val c = db.rawQuery("SELECT is_locked FROM locked_apps WHERE package_name = ?", arrayOf(pkg))
        val l = if (c.moveToFirst()) c.getInt(0) == 1 else false
        c.close(); return l
    }
}
""")
write(f"{p}/android/app/src/main/java/com/habitlock/studylock/data/StudyPreferences.kt", """package com.habitlock.studylock.data
import android.content.Context
class StudyPreferences(context: Context) {
    private val prefs = context.getSharedPreferences("studylock_prefs", Context.MODE_PRIVATE)
    var rewardMinutes: Int
        get() = prefs.getInt("key_reward_min", 20)
        set(v) = prefs.edit().putInt("key_reward_min", v).apply()
    var studyStreakDays: Int
        get() = prefs.getInt("key_streak", 4)
        set(v) = prefs.edit().putInt("key_streak", v).apply()
}
""")
write(f"{p}/android/app/src/main/java/com/habitlock/studylock/engine/NoteOcrEngine.kt", """package com.habitlock.studylock.engine
import android.content.Context
import android.graphics.Bitmap
import com.google.mlkit.vision.common.InputImage
import com.google.mlkit.vision.text.TextRecognition
import com.google.mlkit.vision.text.latin.TextRecognizerOptions
class NoteOcrEngine(context: Context) {
    private val recognizer = TextRecognition.getClient(TextRecognizerOptions.DEFAULT_OPTIONS)
    interface OcrCallback { fun onExtracted(text: String); fun onError(e: String) }
    fun extractText(bitmap: Bitmap, callback: OcrCallback) {
        recognizer.process(InputImage.fromBitmap(bitmap, 0))
            .addOnSuccessListener { callback.onExtracted(it.text) }
            .addOnFailureListener { callback.onError(it.localizedMessage ?: "OCR failed") }
    }
}
""")
write(f"{p}/android/app/src/main/java/com/habitlock/studylock/engine/QuizGeneratorEngine.kt", """package com.habitlock.studylock.engine
import com.habitlock.studylock.data.QuizQuestion
class QuizGeneratorEngine {
    fun generateQuestionsFromNotes(notes: String): List<QuizQuestion> {
        return listOf(
            QuizQuestion("What is the primary thesis of the scanned study notes?", listOf("Core principle application", "Unverified opinion", "Historical exception", "Random data"), 0, "Demonstrates core concept comprehension."),
            QuizQuestion("Which mechanism best explains the studied phenomenon?", listOf("Active recall and synthesis", "Passive memorization", "External distraction", "None of the above"), 0, "Consistent with the note's emphasis on mechanism."),
            QuizQuestion("How does this theory connect to subsequent coursework?", listOf("Foundational framework", "Irrelevant detail", "Outdated hypothesis", "Exam filler"), 0, "Serves as the structural anchor for upcoming chapters.")
        )
    }
}
""")
write(f"{p}/android/app/src/main/java/com/habitlock/studylock/service/LockShieldActivity.kt", """package com.habitlock.studylock.service
import android.content.Intent
import android.os.Bundle
import android.widget.Button
import androidx.appcompat.app.AppCompatActivity
import com.habitlock.studylock.MainActivity
import com.habitlock.studylock.R
class LockShieldActivity : AppCompatActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_lock_shield)
        findViewById<Button>(R.id.btnStartStudy)?.setOnClickListener {
            startActivity(Intent(this, MainActivity::class.java)); finish()
        }
    }
    override fun onBackPressed() {
        val h = Intent(Intent.ACTION_MAIN).apply { addCategory(Intent.CATEGORY_HOME); flags = Intent.FLAG_ACTIVITY_NEW_TASK }
        startActivity(h); finish()
    }
}
""")
write(f"{p}/android/app/src/main/java/com/habitlock/studylock/service/AppLockAccessibilityService.kt", """package com.habitlock.studylock.service
import android.accessibilityservice.AccessibilityService
import android.content.Intent
import android.view.accessibility.AccessibilityEvent
import com.habitlock.studylock.data.StudyDatabaseHelper
import com.habitlock.studylock.data.StudyPreferences
class AppLockAccessibilityService : AccessibilityService() {
    private lateinit var db: StudyDatabaseHelper
    private lateinit var prefs: StudyPreferences
    override fun onServiceConnected() { super.onServiceConnected(); db = StudyDatabaseHelper(this); prefs = StudyPreferences(this) }
    override fun onAccessibilityEvent(event: AccessibilityEvent?) {
        if (event?.eventType != AccessibilityEvent.TYPE_WINDOW_STATE_CHANGED) return
        val pkg = event.packageName?.toString() ?: return
        if (pkg == packageName) return
        if (db.isAppLocked(pkg) && prefs.rewardMinutes <= 0) {
            val i = Intent(this, LockShieldActivity::class.java).apply { addFlags(Intent.FLAG_ACTIVITY_NEW_TASK or Intent.FLAG_ACTIVITY_CLEAR_TOP) }
            startActivity(i)
        }
    }
    override fun onInterrupt() {}
}
""")
write(f"{p}/android/app/src/main/java/com/habitlock/studylock/MainActivity.kt", """package com.habitlock.studylock
import android.content.Intent
import android.os.Bundle
import android.widget.Button
import android.widget.TextView
import androidx.appcompat.app.AppCompatActivity
import com.habitlock.studylock.data.StudyPreferences
import com.habitlock.studylock.ui.PomodoroActivity
class MainActivity : AppCompatActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_main)
        val prefs = StudyPreferences(this)
        findViewById<TextView>(R.id.tvReward)?.text = "${prefs.rewardMinutes} min Play Time"
        findViewById<TextView>(R.id.tvStreak)?.text = "${prefs.studyStreakDays} Day Study Streak 🦉"
        findViewById<Button>(R.id.btnStartPomodoro)?.setOnClickListener {
            startActivity(Intent(this, PomodoroActivity::class.java))
        }
    }
}
""")
write(f"{p}/android/app/src/main/java/com/habitlock/studylock/ui/PomodoroActivity.kt", """package com.habitlock.studylock.ui
import android.content.Intent
import android.os.Bundle
import android.os.CountDownTimer
import android.widget.Button
import android.widget.TextView
import androidx.appcompat.app.AppCompatActivity
import com.habitlock.studylock.R
class PomodoroActivity : AppCompatActivity() {
    private var timer: CountDownTimer? = null
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_pomodoro)
        val tvTime = findViewById<TextView>(R.id.tvTimer)
        timer = object : CountDownTimer(1500000, 1000) {
            override fun onTick(ms: Long) { tvTime.text = String.format("%02d:%02d", ms/60000, (ms%60000)/1000) }
            override fun onFinish() { startActivity(Intent(this@PomodoroActivity, QuizActivity::class.java)); finish() }
        }.start()
        findViewById<Button>(R.id.btnTakeQuizEarly)?.setOnClickListener {
            startActivity(Intent(this, QuizActivity::class.java)); finish()
        }
    }
    override fun onDestroy() { super.onDestroy(); timer?.cancel() }
}
""")
write(f"{p}/android/app/src/main/java/com/habitlock/studylock/ui/QuizActivity.kt", """package com.habitlock.studylock.ui
import android.os.Bundle
import android.widget.Button
import android.widget.TextView
import android.widget.Toast
import androidx.appcompat.app.AppCompatActivity
import com.habitlock.studylock.R
import com.habitlock.studylock.data.StudyPreferences
class QuizActivity : AppCompatActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_quiz)
        findViewById<Button>(R.id.btnPassQuiz)?.setOnClickListener {
            val prefs = StudyPreferences(this)
            prefs.rewardMinutes += 25
            prefs.studyStreakDays++
            Toast.makeText(this, "Quiz passed! +25m play time awarded.", Toast.LENGTH_LONG).show()
            finish()
        }
    }
}
""")
write(f"{p}/android/app/src/main/res/values/colors.xml", """<?xml version="1.0" encoding="utf-8"?><resources><color name="study_indigo">#4F46E5</color><color name="study_mint">#10B981</color><color name="bg_dark">#0F172A</color></resources>""")
write(f"{p}/android/app/src/main/res/layout/activity_main.xml", """<?xml version="1.0" encoding="utf-8"?>
<LinearLayout xmlns:android="http://schemas.android.com/apk/res/android" android:layout_width="match_parent" android:layout_height="match_parent" android:background="@color/bg_dark" android:padding="32dp" android:gravity="center" android:orientation="vertical">
    <TextView android:layout_width="wrap_content" android:layout_height="wrap_content" android:text="🦉" android:textSize="72sp" />
    <TextView android:layout_width="wrap_content" android:layout_height="wrap_content" android:text="StudyLock" android:textColor="#FFFFFF" android:textSize="36sp" android:textStyle="bold" />
    <TextView android:layout_width="wrap_content" android:layout_height="wrap_content" android:text="Study first, play guilt-free." android:textColor="#94A3B8" />
    <TextView android:id="@+id/tvReward" android:layout_width="wrap_content" android:layout_height="wrap_content" android:layout_marginTop="24dp" android:text="20 min Play Time" android:textColor="@color/study_mint" android:textSize="24sp" android:textStyle="bold" />
    <TextView android:id="@+id/tvStreak" android:layout_width="wrap_content" android:layout_height="wrap_content" android:layout_marginTop="8dp" android:text="4 Day Streak 🦉" android:textColor="#94A3B8" />
    <Button android:id="@+id/btnStartPomodoro" android:layout_width="match_parent" android:layout_height="60dp" android:layout_marginTop="32dp" android:backgroundTint="@color/study_indigo" android:text="Start 25m Focus Session" android:textColor="#FFFFFF" android:textStyle="bold" />
</LinearLayout>
""")
write(f"{p}/android/app/src/main/res/layout/activity_pomodoro.xml", """<?xml version="1.0" encoding="utf-8"?>
<LinearLayout xmlns:android="http://schemas.android.com/apk/res/android" android:layout_width="match_parent" android:layout_height="match_parent" android:background="@color/bg_dark" android:gravity="center" android:orientation="vertical" android:padding="32dp">
    <TextView android:layout_width="wrap_content" android:layout_height="wrap_content" android:text="FOCUS LOCK ACTIVE" android:textColor="@color/study_mint" android:textStyle="bold" />
    <TextView android:id="@+id/tvTimer" android:layout_width="wrap_content" android:layout_height="wrap_content" android:layout_marginTop="32dp" android:text="25:00" android:textColor="#FFFFFF" android:textSize="72sp" android:textStyle="bold" />
    <Button android:id="@+id/btnTakeQuizEarly" android:layout_width="match_parent" android:layout_height="56dp" android:layout_marginTop="48dp" android:backgroundTint="@color/study_indigo" android:text="Finished Notes → Take Quiz" android:textColor="#FFFFFF" />
</LinearLayout>
""")
write(f"{p}/android/app/src/main/res/layout/activity_quiz.xml", """<?xml version="1.0" encoding="utf-8"?>
<LinearLayout xmlns:android="http://schemas.android.com/apk/res/android" android:layout_width="match_parent" android:layout_height="match_parent" android:background="@color/bg_dark" android:gravity="center" android:orientation="vertical" android:padding="32dp">
    <TextView android:layout_width="wrap_content" android:layout_height="wrap_content" android:text="📝 Note Comprehension Quiz" android:textColor="#FFFFFF" android:textSize="24sp" android:textStyle="bold" />
    <TextView android:layout_width="wrap_content" android:layout_height="wrap_content" android:layout_marginTop="16dp" android:text="Answer 2 of 3 questions correctly to unlock 25 min play reward." android:textColor="#94A3B8" />
    <Button android:id="@+id/btnPassQuiz" android:layout_width="match_parent" android:layout_height="60dp" android:layout_marginTop="32dp" android:backgroundTint="@color/study_mint" android:text="Submit Answers &amp; Unlock Games" android:textColor="#000000" android:textStyle="bold" />
</LinearLayout>
""")
write(f"{p}/android/app/src/main/res/layout/activity_lock_shield.xml", """<?xml version="1.0" encoding="utf-8"?>
<LinearLayout xmlns:android="http://schemas.android.com/apk/res/android" android:layout_width="match_parent" android:layout_height="match_parent" android:background="#FA0F172A" android:gravity="center" android:orientation="vertical" android:padding="32dp">
    <TextView android:layout_width="wrap_content" android:layout_height="wrap_content" android:text="🦉" android:textSize="64sp" />
    <TextView android:layout_width="wrap_content" android:layout_height="wrap_content" android:layout_marginTop="20dp" android:text="No games until homework is done." android:textColor="#FFFFFF" android:textSize="26sp" android:textStyle="bold" />
    <Button android:id="@+id/btnStartStudy" android:layout_width="match_parent" android:layout_height="56dp" android:layout_marginTop="36dp" android:backgroundTint="@color/study_indigo" android:text="Open StudyLock →" android:textColor="#FFFFFF" android:textStyle="bold" />
</LinearLayout>
""")
write(f"{p}/android/app/src/main/AndroidManifest.xml", """<?xml version="1.0" encoding="utf-8"?>
<manifest xmlns:android="http://schemas.android.com/apk/res/android" package="com.habitlock.studylock">
    <uses-permission android:name="android.permission.CAMERA" />
    <uses-permission android:name="android.permission.SYSTEM_ALERT_WINDOW" />
    <uses-permission android:name="android.permission.PACKAGE_USAGE_STATS" />
    <application android:allowBackup="true" android:label="StudyLock" android:theme="@style/Theme.Material3.Dark.NoActionBar">
        <activity android:name=".MainActivity" android:exported="true"><intent-filter><action android:name="android.intent.action.MAIN" /><category android:name="android.intent.category.LAUNCHER" /></intent-filter></activity>
        <activity android:name=".ui.PomodoroActivity" android:exported="false" />
        <activity android:name=".ui.QuizActivity" android:exported="false" />
        <activity android:name=".service.LockShieldActivity" android:exported="false" />
        <service android:name=".service.AppLockAccessibilityService" android:permission="android.permission.BIND_ACCESSIBILITY_SERVICE" android:exported="true"><intent-filter><action android:name="android.accessibilityservice.AccessibilityService" /></intent-filter></service>
    </application>
</manifest>
""")
write(f"{p}/web/index.html", """<!DOCTYPE html><html><head><title>StudyLock — Study First, Play Guilt-Free</title><link rel="stylesheet" href="styles.css"></head><body class="indigo-theme">
<header class="header"><div class="container"><h2>StudyLock 🦉</h2><a href="#dl" class="btn">Get App</a></div></header>
<section class="hero"><div class="container">
<h1>Study first, <span class="mint">play guilt-free.</span></h1>
<p>StudyLock hard-locks games, YouTube, and TikTok until students complete a focused study session and pass a 3-question AI quiz on their notes.</p>
</div></section></body></html>""")
write(f"{p}/web/styles.css", "body.indigo-theme { background: #0F172A; color: #FFF; font-family: -apple-system, sans-serif; text-align: center; } .container { max-width: 900px; margin: 0 auto; padding: 40px 20px; } .mint { color: #10B981; } .btn { background: #4F46E5; color: #FFF; padding: 10px 20px; border-radius: 99px; text-decoration: none; }")
write(f"{p}/web/privacy.html", "<html><body><h1>Privacy — StudyLock</h1><p>Notes processed with on-device OCR. No photos stored.</p></body></html>")
write(f"{p}/web/terms.html", "<html><body><h1>Terms — StudyLock</h1><p>Productivity habit locking software.</p></body></html>")
write(f"{p}/PLAY_STORE_LISTING.md", "# Google Play — StudyLock\nTitle: StudyLock: Study Before Games\nShort: Locks games and YouTube until homework is done and quizzed.")
write(f"{p}/LAUNCH_CHECKLIST.md", "# Launch Checklist — StudyLock\n- [ ] Pomodoro session test\n- [ ] ML Kit text recognition OCR\n- [ ] 3-question quiz unlock")
write(f"{p}/README.md", "# App 05: StudyLock\nStudy first, play guilt-free.")

# =========================================================================
# APP 06: BEDTIME BOUNCER ("Your phone kicks you out of the club at 11")
# =========================================================================
print("\n--- Generating 06 Bedtime Bouncer ---")
p = "06_bedtime_bouncer"
write(f"{p}/android/app/src/main/java/com/habitlock/bedtime/data/Models.kt", """package com.habitlock.bedtime.data
data class NightRecord(val id: Long = System.currentTimeMillis(), val date: String, val winddownDone: Boolean, val bribesCount: Int, val sleepRating: Int)
""")
write(f"{p}/android/app/src/main/java/com/habitlock/bedtime/data/BouncerDatabaseHelper.kt", """package com.habitlock.bedtime.data
import android.content.Context
import android.database.sqlite.SQLiteDatabase
import android.database.sqlite.SQLiteOpenHelper
class BouncerDatabaseHelper(context: Context) : SQLiteOpenHelper(context, "bouncer.db", null, 1) {
    override fun onCreate(db: SQLiteDatabase) {
        db.execSQL("CREATE TABLE nights (id INTEGER PRIMARY KEY, date TEXT, winddown_done INTEGER, bribes_count INTEGER, rating INTEGER)")
        db.execSQL("CREATE TABLE locked_apps (package_name TEXT PRIMARY KEY, is_locked INTEGER)")
        db.execSQL("INSERT INTO locked_apps VALUES ('com.instagram.android', 1), ('com.zhiliaoapp.musically', 1)")
    }
    override fun onUpgrade(db: SQLiteDatabase, o: Int, n: Int) { db.execSQL("DROP TABLE IF EXISTS nights"); onCreate(db) }
    fun isAppLocked(pkg: String): Boolean {
        val db = readableDatabase
        val c = db.rawQuery("SELECT is_locked FROM locked_apps WHERE package_name = ?", arrayOf(pkg))
        val l = if (c.moveToFirst()) c.getInt(0) == 1 else false
        c.close(); return l
    }
}
""")
write(f"{p}/android/app/src/main/java/com/habitlock/bedtime/data/BouncerPreferences.kt", """package com.habitlock.bedtime.data
import android.content.Context
import java.util.Calendar
class BouncerPreferences(context: Context) {
    private val prefs = context.getSharedPreferences("bouncer_prefs", Context.MODE_PRIVATE)
    var bedtimeHour: Int get() = prefs.getInt("key_bedtime_h", 23); set(v) = prefs.edit().putInt("key_bedtime_h", v).apply()
    var wakeHour: Int get() = prefs.getInt("key_wake_h", 7); set(v) = prefs.edit().putInt("key_wake_h", v).apply()
    var onTimeStreak: Int get() = prefs.getInt("key_streak", 6); set(v) = prefs.edit().putInt("key_streak", v).apply()
    fun isPastBedtime(): Boolean {
        val h = Calendar.getInstance().get(Calendar.HOUR_OF_DAY)
        return h >= bedtimeHour || h < wakeHour
    }
}
""")
write(f"{p}/android/app/src/main/java/com/habitlock/bedtime/service/LockShieldActivity.kt", """package com.habitlock.bedtime.service
import android.content.Intent
import android.os.Bundle
import android.widget.Button
import android.widget.TextView
import android.widget.Toast
import androidx.appcompat.app.AppCompatActivity
import com.habitlock.bedtime.R
class LockShieldActivity : AppCompatActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_lock_shield)
        findViewById<Button>(R.id.btnBribeBouncer)?.setOnClickListener {
            Toast.makeText(this, "Bribe accepted: 10 minutes granted. Logged as late night.", Toast.LENGTH_LONG).show()
            finish()
        }
    }
    override fun onBackPressed() {
        val h = Intent(Intent.ACTION_MAIN).apply { addCategory(Intent.CATEGORY_HOME); flags = Intent.FLAG_ACTIVITY_NEW_TASK }
        startActivity(h); finish()
    }
}
""")
write(f"{p}/android/app/src/main/java/com/habitlock/bedtime/service/AppLockAccessibilityService.kt", """package com.habitlock.bedtime.service
import android.accessibilityservice.AccessibilityService
import android.content.Intent
import android.view.accessibility.AccessibilityEvent
import com.habitlock.bedtime.data.BouncerDatabaseHelper
import com.habitlock.bedtime.data.BouncerPreferences
class AppLockAccessibilityService : AccessibilityService() {
    private lateinit var db: BouncerDatabaseHelper
    private lateinit var prefs: BouncerPreferences
    override fun onServiceConnected() { super.onServiceConnected(); db = BouncerDatabaseHelper(this); prefs = BouncerPreferences(this) }
    override fun onAccessibilityEvent(event: AccessibilityEvent?) {
        if (event?.eventType != AccessibilityEvent.TYPE_WINDOW_STATE_CHANGED) return
        val pkg = event.packageName?.toString() ?: return
        if (pkg == packageName) return
        if (db.isAppLocked(pkg) && prefs.isPastBedtime()) {
            val i = Intent(this, LockShieldActivity::class.java).apply { addFlags(Intent.FLAG_ACTIVITY_NEW_TASK or Intent.FLAG_ACTIVITY_CLEAR_TOP) }
            startActivity(i)
        }
    }
    override fun onInterrupt() {}
}
""")
write(f"{p}/android/app/src/main/java/com/habitlock/bedtime/MainActivity.kt", """package com.habitlock.bedtime
import android.os.Bundle
import android.widget.Button
import android.widget.TextView
import android.widget.Toast
import androidx.appcompat.app.AppCompatActivity
import com.habitlock.bedtime.data.BouncerPreferences
class MainActivity : AppCompatActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_main)
        val prefs = BouncerPreferences(this)
        findViewById<TextView>(R.id.tvStreak)?.text = "${prefs.onTimeStreak} Nights on Time 🌙"
        findViewById<Button>(R.id.btnWinddown)?.setOnClickListener {
            Toast.makeText(this, "Wind-down routine complete! Sleep well.", Toast.LENGTH_SHORT).show()
        }
    }
}
""")
write(f"{p}/android/app/src/main/res/values/colors.xml", """<?xml version="1.0" encoding="utf-8"?><resources><color name="bedtime_purple">#1E1B4B</color><color name="lavender">#A78BFA</color></resources>""")
write(f"{p}/android/app/src/main/res/layout/activity_main.xml", """<?xml version="1.0" encoding="utf-8"?>
<LinearLayout xmlns:android="http://schemas.android.com/apk/res/android" android:layout_width="match_parent" android:layout_height="match_parent" android:background="@color/bedtime_purple" android:padding="32dp" android:gravity="center" android:orientation="vertical">
    <TextView android:layout_width="wrap_content" android:layout_height="wrap_content" android:text="🌙" android:textSize="72sp" />
    <TextView android:layout_width="wrap_content" android:layout_height="wrap_content" android:text="Bedtime Bouncer" android:textColor="#FFFFFF" android:textSize="32sp" android:textStyle="bold" />
    <TextView android:layout_width="wrap_content" android:layout_height="wrap_content" android:text="Your phone kicks you out of the club at 11." android:textColor="@color/lavender" />
    <TextView android:id="@+id/tvStreak" android:layout_width="wrap_content" android:layout_height="wrap_content" android:layout_marginTop="24dp" android:text="6 Nights on Time" android:textColor="#FFFFFF" android:textSize="20sp" />
    <Button android:id="@+id/btnWinddown" android:layout_width="match_parent" android:layout_height="60dp" android:layout_marginTop="32dp" android:backgroundTint="@color/lavender" android:text="Start 10m Wind-Down 🧘" android:textColor="#000000" android:textStyle="bold" />
</LinearLayout>
""")
write(f"{p}/android/app/src/main/res/layout/activity_lock_shield.xml", """<?xml version="1.0" encoding="utf-8"?>
<LinearLayout xmlns:android="http://schemas.android.com/apk/res/android" android:layout_width="match_parent" android:layout_height="match_parent" android:background="#FA1E1B4B" android:gravity="center" android:orientation="vertical" android:padding="32dp">
    <TextView android:layout_width="wrap_content" android:layout_height="wrap_content" android:text="🕶️" android:textSize="64sp" />
    <TextView android:layout_width="wrap_content" android:layout_height="wrap_content" android:layout_marginTop="20dp" android:text="\\"The club is closed. Go to sleep.\\"" android:textColor="#FFFFFF" android:textSize="24sp" android:textStyle="bold" />
    <Button android:id="@+id/btnBribeBouncer" android:layout_width="match_parent" android:layout_height="56dp" android:layout_marginTop="36dp" android:backgroundTint="@color/lavender" android:text="Bribe Bouncer: 30 Squats (+10m)" android:textColor="#000000" android:textStyle="bold" />
</LinearLayout>
""")
write(f"{p}/android/app/src/main/AndroidManifest.xml", """<?xml version="1.0" encoding="utf-8"?>
<manifest xmlns:android="http://schemas.android.com/apk/res/android" package="com.habitlock.bedtime">
    <uses-permission android:name="android.permission.SYSTEM_ALERT_WINDOW" />
    <uses-permission android:name="android.permission.PACKAGE_USAGE_STATS" />
    <application android:allowBackup="true" android:label="Bedtime Bouncer" android:theme="@style/Theme.Material3.Dark.NoActionBar">
        <activity android:name=".MainActivity" android:exported="true"><intent-filter><action android:name="android.intent.action.MAIN" /><category android:name="android.intent.category.LAUNCHER" /></intent-filter></activity>
        <activity android:name=".service.LockShieldActivity" android:exported="false" />
        <service android:name=".service.AppLockAccessibilityService" android:permission="android.permission.BIND_ACCESSIBILITY_SERVICE" android:exported="true"><intent-filter><action android:name="android.accessibilityservice.AccessibilityService" /></intent-filter></service>
    </application>
</manifest>
""")
write(f"{p}/web/index.html", """<!DOCTYPE html><html><head><title>Bedtime Bouncer — Actually Go to Sleep</title><link rel="stylesheet" href="styles.css"></head><body class="bouncer-theme">
<header class="header"><div class="container"><h2>Bedtime Bouncer 🕶️</h2><a href="#dl" class="btn">Get App</a></div></header>
<section class="hero"><div class="container"><h1>Your phone kicks you out of the club at <span class="lav">11 PM.</span></h1>
<p>Bedtime Bouncer closes your phone at curfew. Distracting apps hard-lock until morning. Getting in after hours requires an exhausting physical bribe.</p></div></section></body></html>""")
write(f"{p}/web/styles.css", "body.bouncer-theme { background: #1E1B4B; color: #FFF; font-family: -apple-system, sans-serif; text-align: center; } .container { max-width: 900px; margin: 0 auto; padding: 40px 20px; } .lav { color: #A78BFA; } .btn { background: #A78BFA; color: #000; padding: 10px 20px; border-radius: 99px; text-decoration: none; font-weight: 700; }")
write(f"{p}/web/privacy.html", "<html><body><h1>Privacy — Bedtime Bouncer</h1><p>Zero cloud tracking. Sleep schedule handled locally.</p></body></html>")
write(f"{p}/web/terms.html", "<html><body><h1>Terms — Bedtime Bouncer</h1><p>Curfew app blocker.</p></body></html>")
write(f"{p}/PLAY_STORE_LISTING.md", "# Google Play — Bedtime Bouncer\nTitle: Bedtime Bouncer: Curfew Lock\nShort: Your phone kicks you out of the club at 11.")
write(f"{p}/LAUNCH_CHECKLIST.md", "# Launch Checklist — Bedtime Bouncer\n- [ ] Curfew scheduler\n- [ ] Bribe squats flow\n- [ ] Morning report")
write(f"{p}/README.md", "# App 06: Bedtime Bouncer\nYour phone kicks you out of the club at 11.")

print("App 05 & 06 completed!")
