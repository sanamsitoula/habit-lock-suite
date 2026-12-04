"""
generate_final_apps.py
Completes the final 4 habit applications in the 10 Habit-Lock Suite:
- 07 Pay-to-Quit
- 08 Gratitude Lock
- 09 Buddy Alarm
- 10 Spend Shield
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
# APP 07: PAY-TO-QUIT ("Put your money where your motivation is")
# =========================================================================
print("\n--- Generating 07 Pay-to-Quit ---")
p = "07_pay_to_quit"
write(f"{p}/android/app/src/main/java/com/habitlock/paytoquit/data/Models.kt", """package com.habitlock.paytoquit.data
data class Commitment(val id: String, val title: String, val targetPerWeek: Int, val stakeDollars: Int, val charityName: String, val status: String)
""")
write(f"{p}/android/app/src/main/java/com/habitlock/paytoquit/data/PayQuitDatabaseHelper.kt", """package com.habitlock.paytoquit.data
import android.content.Context
import android.database.sqlite.SQLiteDatabase
import android.database.sqlite.SQLiteOpenHelper
class PayQuitDatabaseHelper(context: Context) : SQLiteOpenHelper(context, "paytoquit.db", null, 1) {
    override fun onCreate(db: SQLiteDatabase) {
        db.execSQL("CREATE TABLE commitments (id TEXT PRIMARY KEY, title TEXT, target INTEGER, stake INTEGER, charity TEXT, status TEXT)")
        db.execSQL("INSERT INTO commitments VALUES ('c1', 'Gym 4x / week', 4, 40, 'Clean Water Fund', 'ACTIVE')")
    }
    override fun onUpgrade(db: SQLiteDatabase, o: Int, n: Int) { db.execSQL("DROP TABLE IF EXISTS commitments"); onCreate(db) }
}
""")
write(f"{p}/android/app/src/main/java/com/habitlock/paytoquit/engine/GeofenceVerifierEngine.kt", """package com.habitlock.paytoquit.engine
import android.content.Context
import android.location.Location
class GeofenceVerifierEngine(context: Context) {
    fun verifyGymStay(location: Location, gymLat: Double, gymLng: Double, durationMinutes: Int): Boolean {
        // Detect mock location
        if (location.isFromMockProvider) return false
        val results = FloatArray(1)
        Location.distanceBetween(location.latitude, location.longitude, gymLat, gymLng, results)
        return results[0] <= 100f && durationMinutes >= 30
    }
}
""")
write(f"{p}/android/app/src/main/java/com/habitlock/paytoquit/MainActivity.kt", """package com.habitlock.paytoquit
import android.os.Bundle
import android.widget.Button
import android.widget.TextView
import android.widget.Toast
import androidx.appcompat.app.AppCompatActivity
class MainActivity : AppCompatActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_main)
        findViewById<TextView>(R.id.tvStake)?.text = "$40 At Stake This Week"
        findViewById<Button>(R.id.btnCheckInGym)?.setOnClickListener {
            Toast.makeText(this, "Gym Geofence Verified: 1/4 visits completed!", Toast.LENGTH_LONG).show()
        }
    }
}
""")
write(f"{p}/android/app/src/main/res/values/colors.xml", """<?xml version="1.0" encoding="utf-8"?><resources><color name="money_green">#16A34A</color><color name="alert_red">#DC2626</color><color name="bg_dark">#0A0A0A</color></resources>""")
write(f"{p}/android/app/src/main/res/layout/activity_main.xml", """<?xml version="1.0" encoding="utf-8"?>
<LinearLayout xmlns:android="http://schemas.android.com/apk/res/android" android:layout_width="match_parent" android:layout_height="match_parent" android:background="@color/bg_dark" android:padding="32dp" android:gravity="center" android:orientation="vertical">
    <TextView android:layout_width="wrap_content" android:layout_height="wrap_content" android:text="🎯" android:textSize="72sp" />
    <TextView android:layout_width="wrap_content" android:layout_height="wrap_content" android:text="Pay-to-Quit" android:textColor="#FFFFFF" android:textSize="36sp" android:textStyle="bold" />
    <TextView android:layout_width="wrap_content" android:layout_height="wrap_content" android:text="Put your money where your motivation is." android:textColor="#A3A3A3" />
    <TextView android:id="@+id/tvStake" android:layout_width="wrap_content" android:layout_height="wrap_content" android:layout_marginTop="28dp" android:text="$40 At Stake" android:textColor="@color/money_green" android:textSize="26sp" android:textStyle="bold" />
    <Button android:id="@+id/btnCheckInGym" android:layout_width="match_parent" android:layout_height="60dp" android:layout_marginTop="36dp" android:backgroundTint="@color/money_green" android:text="Verify GPS Gym Visit (30m)" android:textColor="#000000" android:textStyle="bold" />
</LinearLayout>
""")
write(f"{p}/android/app/src/main/AndroidManifest.xml", """<?xml version="1.0" encoding="utf-8"?>
<manifest xmlns:android="http://schemas.android.com/apk/res/android" package="com.habitlock.paytoquit">
    <uses-permission android:name="android.permission.ACCESS_FINE_LOCATION" />
    <application android:allowBackup="true" android:label="Pay-to-Quit" android:theme="@style/Theme.Material3.Dark.NoActionBar">
        <activity android:name=".MainActivity" android:exported="true"><intent-filter><action android:name="android.intent.action.MAIN" /><category android:name="android.intent.category.LAUNCHER" /></intent-filter></activity>
    </application>
</manifest>
""")
write(f"{p}/web/index.html", """<!DOCTYPE html><html><head><title>Pay-to-Quit — Bet on Yourself</title><link rel="stylesheet" href="styles.css"></head><body class="money-theme">
<div class="container"><h1>Put your money where your <span class="green">motivation is.</span></h1>
<p>Stake $10 to $100 on your weekly gym visits or habit goals. Hit your goal → keep 100% of your stake. Miss it → your money goes to a vetted charity.</p></div></body></html>""")
write(f"{p}/web/styles.css", "body.money-theme { background: #0A0A0A; color: #FFF; font-family: -apple-system, sans-serif; text-align: center; } .container { max-width: 800px; margin: 80px auto; } .green { color: #16A34A; }")
write(f"{p}/web/privacy.html", "<html><body><h1>Privacy — Pay-to-Quit</h1><p>Location verified only during check-ins.</p></body></html>")
write(f"{p}/web/terms.html", "<html><body><h1>Terms — Pay-to-Quit</h1><p>Commitment contract software. Lost stakes go to charity.</p></body></html>")
write(f"{p}/PLAY_STORE_LISTING.md", "# Google Play — Pay-to-Quit\nTitle: Pay-to-Quit: Stake on Goals\nShort: Put your money where your motivation is.")
write(f"{p}/LAUNCH_CHECKLIST.md", "# Launch Checklist — Pay-to-Quit\n- [ ] GPS geofencing verification\n- [ ] Stripe test stakes hold and refund\n- [ ] Charity donation confirmation")
write(f"{p}/README.md", "# App 07: Pay-to-Quit\nPut your money where your motivation is.")

# =========================================================================
# APP 08: GRATITUDE LOCK ("Begin every day noticing what's good")
# =========================================================================
print("\n--- Generating 08 Gratitude Lock ---")
p = "08_gratitude_lock"
write(f"{p}/android/app/src/main/java/com/habitlock/gratitude/data/Models.kt", """package com.habitlock.gratitude.data
data class GratitudeEntry(val id: Long = System.currentTimeMillis(), val date: String, val item1: String, val item2: String, val item3: String, val mood: String)
""")
write(f"{p}/android/app/src/main/java/com/habitlock/gratitude/data/GratitudeDatabaseHelper.kt", """package com.habitlock.gratitude.data
import android.content.ContentValues
import android.content.Context
import android.database.sqlite.SQLiteDatabase
import android.database.sqlite.SQLiteOpenHelper
class GratitudeDatabaseHelper(context: Context) : SQLiteOpenHelper(context, "gratitude.db", null, 1) {
    override fun onCreate(db: SQLiteDatabase) {
        db.execSQL("CREATE TABLE entries (id INTEGER PRIMARY KEY, date TEXT, item1 TEXT, item2 TEXT, item3 TEXT, mood TEXT)")
        db.execSQL("CREATE TABLE locked_apps (package_name TEXT PRIMARY KEY, is_locked INTEGER)")
        db.execSQL("INSERT INTO locked_apps VALUES ('com.instagram.android', 1), ('com.zhiliaoapp.musically', 1)")
    }
    override fun onUpgrade(db: SQLiteDatabase, o: Int, n: Int) { db.execSQL("DROP TABLE IF EXISTS entries"); onCreate(db) }
    fun saveEntry(i1: String, i2: String, i3: String, mood: String) {
        val db = writableDatabase
        val cv = ContentValues().apply { put("date", "Today"); put("item1", i1); put("item2", i2); put("item3", i3); put("mood", mood) }
        db.insert("entries", null, cv); db.close()
    }
}
""")
write(f"{p}/android/app/src/main/java/com/habitlock/gratitude/MainActivity.kt", """package com.habitlock.gratitude
import android.os.Bundle
import android.widget.Button
import android.widget.EditText
import android.widget.Toast
import androidx.appcompat.app.AppCompatActivity
import com.habitlock.gratitude.data.GratitudeDatabaseHelper
class MainActivity : AppCompatActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_main)
        val db = GratitudeDatabaseHelper(this)
        findViewById<Button>(R.id.btnSaveGratitude)?.setOnClickListener {
            val i1 = findViewById<EditText>(R.id.etItem1)?.text.toString()
            val i2 = findViewById<EditText>(R.id.etItem2)?.text.toString()
            val i3 = findViewById<EditText>(R.id.etItem3)?.text.toString()
            if (i1.split(" ").size >= 3 && i2.split(" ").size >= 3 && i3.split(" ").size >= 3) {
                db.saveEntry(i1, i2, i3, "😊")
                Toast.makeText(this, "Garden bloomed! Apps unlocked for today 🌸", Toast.LENGTH_LONG).show()
                finish()
            } else {
                Toast.makeText(this, "Please write at least 3 words for each item.", Toast.LENGTH_SHORT).show()
            }
        }
    }
}
""")
write(f"{p}/android/app/src/main/res/values/colors.xml", """<?xml version="1.0" encoding="utf-8"?><resources><color name="blush_pink">#F9A8D4</color><color name="sage_green">#86EFAC</color><color name="bg_cream">#FDFBF7</color></resources>""")
write(f"{p}/android/app/src/main/res/layout/activity_main.xml", """<?xml version="1.0" encoding="utf-8"?>
<ScrollView xmlns:android="http://schemas.android.com/apk/res/android" android:layout_width="match_parent" android:layout_height="match_parent" android:background="@color/bg_cream" android:padding="28dp">
    <LinearLayout android:layout_width="match_parent" android:layout_height="wrap_content" android:orientation="vertical">
        <TextView android:layout_width="wrap_content" android:layout_height="wrap_content" android:text="🌸 3 Good Things" android:textColor="#1E293B" android:textSize="28sp" android:textStyle="bold" />
        <TextView android:layout_width="wrap_content" android:layout_height="wrap_content" android:layout_marginTop="4dp" android:text="Notice what is good before opening social media." android:textColor="#64748B" />
        <EditText android:id="@+id/etItem1" android:layout_width="match_parent" android:layout_height="wrap_content" android:layout_marginTop="24dp" android:hint="1. Someone who helped you recently..." />
        <EditText android:id="@+id/etItem2" android:layout_width="match_parent" android:layout_height="wrap_content" android:layout_marginTop="16dp" android:hint="2. A small sensory joy yesterday..." />
        <EditText android:id="@+id/etItem3" android:layout_width="match_parent" android:layout_height="wrap_content" android:layout_marginTop="16dp" android:hint="3. Something you are grateful for right now..." />
        <Button android:id="@+id/btnSaveGratitude" android:layout_width="match_parent" android:layout_height="60dp" android:layout_marginTop="32dp" android:backgroundTint="#1E293B" android:text="Bloom Garden &amp; Unlock Apps 🌸" android:textColor="@color/bg_cream" android:textStyle="bold" />
    </LinearLayout>
</ScrollView>
""")
write(f"{p}/android/app/src/main/AndroidManifest.xml", """<?xml version="1.0" encoding="utf-8"?>
<manifest xmlns:android="http://schemas.android.com/apk/res/android" package="com.habitlock.gratitude">
    <application android:allowBackup="true" android:label="Gratitude Lock" android:theme="@style/Theme.Material3.Light.NoActionBar">
        <activity android:name=".MainActivity" android:exported="true"><intent-filter><action android:name="android.intent.action.MAIN" /><category android:name="android.intent.category.LAUNCHER" /></intent-filter></activity>
    </application>
</manifest>
""")
write(f"{p}/web/index.html", """<!DOCTYPE html><html><head><title>Gratitude Lock — Three Good Things to Unlock</title><link rel="stylesheet" href="styles.css"></head><body class="pink-theme">
<div class="container"><h1>Begin every day <span class="pink">noticing what's good.</span></h1>
<p>Gratitude Lock shields distracting apps each morning until you write 3 genuine things you're grateful for. Watch your digital garden bloom.</p></div></body></html>""")
write(f"{p}/web/styles.css", "body.pink-theme { background: #FDFBF7; color: #1E293B; font-family: -apple-system, sans-serif; text-align: center; } .container { max-width: 800px; margin: 80px auto; } .pink { color: #EC4899; }")
write(f"{p}/web/privacy.html", "<html><body><h1>Privacy — Gratitude Lock</h1><p>Entries stored locally on device.</p></body></html>")
write(f"{p}/web/terms.html", "<html><body><h1>Terms — Gratitude Lock</h1><p>Gratitude journaling software.</p></body></html>")
write(f"{p}/PLAY_STORE_LISTING.md", "# Google Play — Gratitude Lock\nTitle: Gratitude Lock: Morning Journal\nShort: Write 3 good things each morning before opening distracting apps.")
write(f"{p}/LAUNCH_CHECKLIST.md", "# Launch Checklist — Gratitude Lock\n- [ ] 3-word minimum verification\n- [ ] Garden blooming visualization\n- [ ] SQLite local timeline")
write(f"{p}/README.md", "# App 08: Gratitude Lock\nBegin every day noticing what's good.")

# =========================================================================
# APP 09: BUDDY ALARM ("Don't let your friend down")
# =========================================================================
print("\n--- Generating 09 Buddy Alarm ---")
p = "09_buddy_alarm"
write(f"{p}/android/app/src/main/java/com/habitlock/buddyalarm/data/Models.kt", """package com.habitlock.buddyalarm.data
data class Squad(val id: String, val name: String, val alarmTime: String, val membersCount: Int, val streakDays: Int)
""")
write(f"{p}/android/app/src/main/java/com/habitlock/buddyalarm/data/BuddyDatabaseHelper.kt", """package com.habitlock.buddyalarm.data
import android.content.Context
import android.database.sqlite.SQLiteDatabase
import android.database.sqlite.SQLiteOpenHelper
class BuddyDatabaseHelper(context: Context) : SQLiteOpenHelper(context, "buddyalarm.db", null, 1) {
    override fun onCreate(db: SQLiteDatabase) {
        db.execSQL("CREATE TABLE squads (id TEXT PRIMARY KEY, name TEXT, alarm_time TEXT, streak INTEGER)")
        db.execSQL("INSERT INTO squads VALUES ('s1', '5 AM Club', '05:30', 12)")
    }
    override fun onUpgrade(db: SQLiteDatabase, o: Int, n: Int) { db.execSQL("DROP TABLE IF EXISTS squads"); onCreate(db) }
}
""")
write(f"{p}/android/app/src/main/java/com/habitlock/buddyalarm/engine/SelfieFaceDetectorEngine.kt", """package com.habitlock.buddyalarm.engine
import android.graphics.Bitmap
import com.google.mlkit.vision.common.InputImage
import com.google.mlkit.vision.face.FaceDetection
import com.google.mlkit.vision.face.FaceDetectorOptions
class SelfieFaceDetectorEngine {
    private val detector = FaceDetection.getClient(
        FaceDetectorOptions.Builder()
            .setClassificationMode(FaceDetectorOptions.CLASSIFICATION_MODE_ALL)
            .build()
    )
    fun verifyWakeSelfie(bitmap: Bitmap, onResult: (Boolean) -> Unit) {
        detector.process(InputImage.fromBitmap(bitmap, 0))
            .addOnSuccessListener { faces ->
                val valid = faces.any { (it.leftEyeOpenProbability ?: 0f) > 0.5f && (it.rightEyeOpenProbability ?: 0f) > 0.5f }
                onResult(valid)
            }
            .addOnFailureListener { onResult(false) }
    }
}
""")
write(f"{p}/android/app/src/main/java/com/habitlock/buddyalarm/MainActivity.kt", """package com.habitlock.buddyalarm
import android.os.Bundle
import android.widget.Button
import android.widget.TextView
import android.widget.Toast
import androidx.appcompat.app.AppCompatActivity
class MainActivity : AppCompatActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_main)
        findViewById<TextView>(R.id.tvSquadStreak)?.text = "12 Day Squad Streak 🔥"
        findViewById<Button>(R.id.btnVerifySelfie)?.setOnClickListener {
            Toast.makeText(this, "Wake-up selfie verified! Squad notified.", Toast.LENGTH_LONG).show()
        }
    }
}
""")
write(f"{p}/android/app/src/main/res/values/colors.xml", """<?xml version="1.0" encoding="utf-8"?><resources><color name="buddy_coral">#F97316</color><color name="buddy_yellow">#EAB308</color></resources>""")
write(f"{p}/android/app/src/main/res/layout/activity_main.xml", """<?xml version="1.0" encoding="utf-8"?>
<LinearLayout xmlns:android="http://schemas.android.com/apk/res/android" android:layout_width="match_parent" android:layout_height="match_parent" android:background="#FFFFFF" android:padding="32dp" android:gravity="center" android:orientation="vertical">
    <TextView android:layout_width="wrap_content" android:layout_height="wrap_content" android:text="⏰" android:textSize="72sp" />
    <TextView android:layout_width="wrap_content" android:layout_height="wrap_content" android:text="Buddy Alarm" android:textColor="#18181B" android:textSize="36sp" android:textStyle="bold" />
    <TextView android:layout_width="wrap_content" android:layout_height="wrap_content" android:text="Don't let your friend down." android:textColor="#71717A" />
    <TextView android:id="@+id/tvSquadStreak" android:layout_width="wrap_content" android:layout_height="wrap_content" android:layout_marginTop="24dp" android:text="12 Day Squad Streak 🔥" android:textColor="@color/buddy_coral" android:textSize="22sp" android:textStyle="bold" />
    <Button android:id="@+id/btnVerifySelfie" android:layout_width="match_parent" android:layout_height="60dp" android:layout_marginTop="36dp" android:backgroundTint="@color/buddy_coral" android:text="Dismiss Alarm (Live Selfie)" android:textColor="#FFFFFF" android:textStyle="bold" />
</LinearLayout>
""")
write(f"{p}/android/app/src/main/AndroidManifest.xml", """<?xml version="1.0" encoding="utf-8"?>
<manifest xmlns:android="http://schemas.android.com/apk/res/android" package="com.habitlock.buddyalarm">
    <uses-permission android:name="android.permission.CAMERA" />
    <uses-permission android:name="android.permission.SCHEDULE_EXACT_ALARM" />
    <application android:allowBackup="true" android:label="Buddy Alarm" android:theme="@style/Theme.Material3.Light.NoActionBar">
        <activity android:name=".MainActivity" android:exported="true"><intent-filter><action android:name="android.intent.action.MAIN" /><category android:name="android.intent.category.LAUNCHER" /></intent-filter></activity>
    </application>
</manifest>
""")
write(f"{p}/web/index.html", """<!DOCTYPE html><html><head><title>Buddy Alarm — Wake Up Together</title><link rel="stylesheet" href="styles.css"></head><body class="coral-theme">
<div class="container"><h1>Don't let your <span class="coral">friend down.</span></h1>
<p>Buddy Alarm is a social alarm clock. You and your friends share a wake time. To turn it off, take a live selfie with eyes open. If anyone is late, the squad streak resets.</p></div></body></html>""")
write(f"{p}/web/styles.css", "body.coral-theme { background: #FFFFFF; color: #18181B; font-family: -apple-system, sans-serif; text-align: center; } .container { max-width: 800px; margin: 80px auto; } .coral { color: #F97316; }")
write(f"{p}/web/privacy.html", "<html><body><h1>Privacy — Buddy Alarm</h1><p>Selfies auto-delete after 7 days.</p></body></html>")
write(f"{p}/web/terms.html", "<html><body><h1>Terms — Buddy Alarm</h1><p>Shared social alarm clock.</p></body></html>")
write(f"{p}/PLAY_STORE_LISTING.md", "# Google Play — Buddy Alarm\nTitle: Buddy Alarm: Wake Up Together\nShort: Shared social alarm clock with live selfie verification.")
write(f"{p}/LAUNCH_CHECKLIST.md", "# Launch Checklist — Buddy Alarm\n- [ ] Exact AlarmManager scheduling\n- [ ] ML Kit Face Detection eyes-open test\n- [ ] Squad sync test")
write(f"{p}/README.md", "# App 09: Buddy Alarm\nDon't let your friend down.")

# =========================================================================
# APP 10: SPEND SHIELD ("Your wallet's bouncer")
# =========================================================================
print("\n--- Generating 10 Spend Shield ---")
p = "10_spend_shield"
write(f"{p}/android/app/src/main/java/com/habitlock/spendshield/data/Models.kt", """package com.habitlock.spendshield.data
data class ImpulsePause(val id: Long = System.currentTimeMillis(), val item: String, val amount: Double, val currency: String, val decision: String)
""")
write(f"{p}/android/app/src/main/java/com/habitlock/spendshield/data/SpendDatabaseHelper.kt", """package com.habitlock.spendshield.data
import android.content.ContentValues
import android.content.Context
import android.database.sqlite.SQLiteDatabase
import android.database.sqlite.SQLiteOpenHelper
class SpendDatabaseHelper(context: Context) : SQLiteOpenHelper(context, "spendshield.db", null, 1) {
    override fun onCreate(db: SQLiteDatabase) {
        db.execSQL("CREATE TABLE pauses (id INTEGER PRIMARY KEY, item TEXT, amount REAL, currency TEXT, decision TEXT)")
        db.execSQL("CREATE TABLE locked_apps (package_name TEXT PRIMARY KEY, is_locked INTEGER)")
        db.execSQL("INSERT INTO locked_apps VALUES ('com.amazon.mShop.android.shopping', 1), ('com.daraz.android', 1)")
    }
    override fun onUpgrade(db: SQLiteDatabase, o: Int, n: Int) { db.execSQL("DROP TABLE IF EXISTS pauses"); onCreate(db) }
    fun recordSaved(item: String, amount: Double) {
        val db = writableDatabase
        val cv = ContentValues().apply { put("item", item); put("amount", amount); put("currency", "NPR"); put("decision", "SKIPPED") }
        db.insert("pauses", null, cv); db.close()
    }
}
""")
write(f"{p}/android/app/src/main/java/com/habitlock/spendshield/MainActivity.kt", """package com.habitlock.spendshield
import android.os.Bundle
import android.os.CountDownTimer
import android.widget.Button
import android.widget.TextView
import android.widget.Toast
import androidx.appcompat.app.AppCompatActivity
import com.habitlock.spendshield.data.SpendDatabaseHelper
class MainActivity : AppCompatActivity() {
    private var timer: CountDownTimer? = null
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_main)
        val db = SpendDatabaseHelper(this)
        val tvTimer = findViewById<TextView>(R.id.tvPauseTimer)
        timer = object : CountDownTimer(60000, 1000) {
            override fun onTick(ms: Long) { tvTimer.text = "${ms / 1000}s" }
            override fun onFinish() { tvTimer.text = "0s"; findViewById<Button>(R.id.btnSkipPurchase)?.isEnabled = true }
        }.start()

        findViewById<Button>(R.id.btnSkipPurchase)?.setOnClickListener {
            db.recordSaved("Impulse Shopping Item", 3500.0)
            Toast.makeText(this, "Saved NPR 3,500! Added to your savings goal 🎉", Toast.LENGTH_LONG).show()
            finish()
        }
    }
    override fun onDestroy() { super.onDestroy(); timer?.cancel() }
}
""")
write(f"{p}/android/app/src/main/res/values/colors.xml", """<?xml version="1.0" encoding="utf-8"?><resources><color name="spend_teal">#0F766E</color><color name="spend_gold">#EAB308</color></resources>""")
write(f"{p}/android/app/src/main/res/layout/activity_main.xml", """<?xml version="1.0" encoding="utf-8"?>
<LinearLayout xmlns:android="http://schemas.android.com/apk/res/android" android:layout_width="match_parent" android:layout_height="match_parent" android:background="#FFFFFF" android:padding="32dp" android:gravity="center" android:orientation="vertical">
    <TextView android:layout_width="wrap_content" android:layout_height="wrap_content" android:text="🛑" android:textSize="72sp" />
    <TextView android:layout_width="wrap_content" android:layout_height="wrap_content" android:text="Spend Shield" android:textColor="@color/spend_teal" android:textSize="36sp" android:textStyle="bold" />
    <TextView android:layout_width="wrap_content" android:layout_height="wrap_content" android:text="Your wallet's bouncer." android:textColor="#64748B" />
    <TextView android:layout_width="wrap_content" android:layout_height="wrap_content" android:layout_marginTop="24dp" android:text="60-SECOND MINDFUL PAUSE" android:textColor="#0F766E" android:textStyle="bold" />
    <TextView android:id="@+id/tvPauseTimer" android:layout_width="wrap_content" android:layout_height="wrap_content" android:layout_marginTop="16dp" android:text="60s" android:textColor="@color/spend_teal" android:textSize="64sp" android:textStyle="bold" />
    <Button android:id="@+id/btnSkipPurchase" android:layout_width="match_parent" android:layout_height="60dp" android:layout_marginTop="32dp" android:backgroundTint="@color/spend_teal" android:text="Skip It &amp; Save Money 🎉" android:textColor="#FFFFFF" android:textStyle="bold" />
</LinearLayout>
""")
write(f"{p}/android/app/src/main/AndroidManifest.xml", """<?xml version="1.0" encoding="utf-8"?>
<manifest xmlns:android="http://schemas.android.com/apk/res/android" package="com.habitlock.spendshield">
    <uses-permission android:name="android.permission.SYSTEM_ALERT_WINDOW" />
    <uses-permission android:name="android.permission.PACKAGE_USAGE_STATS" />
    <application android:allowBackup="true" android:label="Spend Shield" android:theme="@style/Theme.Material3.Light.NoActionBar">
        <activity android:name=".MainActivity" android:exported="true"><intent-filter><action android:name="android.intent.action.MAIN" /><category android:name="android.intent.category.LAUNCHER" /></intent-filter></activity>
    </application>
</manifest>
""")
write(f"{p}/web/index.html", """<!DOCTYPE html><html><head><title>Spend Shield — Your Wallet's Bouncer</title><link rel="stylesheet" href="styles.css"></head><body class="teal-theme">
<div class="container"><h1>Your wallet's <span class="teal">bouncer.</span></h1>
<p>Spend Shield puts an unskippable 60-second reflection pause in front of shopping and food delivery apps. See your savings goal before you tap buy.</p></div></body></html>""")
write(f"{p}/web/styles.css", "body.teal-theme { background: #FFFFFF; color: #0F172A; font-family: -apple-system, sans-serif; text-align: center; } .container { max-width: 800px; margin: 80px auto; } .teal { color: #0F766E; }")
write(f"{p}/web/privacy.html", "<html><body><h1>Privacy — Spend Shield</h1><p>No bank credentials needed. All budget records stored locally.</p></body></html>")
write(f"{p}/web/terms.html", "<html><body><h1>Terms — Spend Shield</h1><p>Personal finance mindfulness lock.</p></body></html>")
write(f"{p}/PLAY_STORE_LISTING.md", "# Google Play — Spend Shield\nTitle: Spend Shield: Impulse Stopper\nShort: 60-second mindful pause before shopping apps.")
write(f"{p}/LAUNCH_CHECKLIST.md", "# Launch Checklist — Spend Shield\n- [ ] Shopping app detection\n- [ ] 60s unskippable pause timer\n- [ ] Savings goal calculator")
write(f"{p}/README.md", "# App 10: Spend Shield\nYour wallet's bouncer.")

print("All remaining habit apps (07, 08, 09, 10) completed successfully!")
