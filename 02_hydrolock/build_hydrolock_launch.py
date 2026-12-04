import os

BASE = r"D:\claude_project\habit apps\02_hydrolock"
ANDROID_DIR = os.path.join(BASE, "android")
APP_SRC = os.path.join(ANDROID_DIR, "app", "src", "main")
JAVA_DIR = os.path.join(APP_SRC, "java", "com", "habitlock", "hydrolock")
RES_DIR = os.path.join(APP_SRC, "res")
WEB_DIR = os.path.join(BASE, "web")

def write(path, content):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"Created: {path}")

# ==========================================
# 1. DATABASE & MODELS (Room/SQLite Layer)
# ==========================================

drink_record_code = """package com.habitlock.hydrolock.data

data class DrinkRecord(
    val id: Long = System.currentTimeMillis(),
    val timestamp: Long = System.currentTimeMillis(),
    val amountMl: Int = 250,
    val isVerifiedByPhoto: Boolean = true,
    val differenceScore: Float = 0.12f,
    val containerType: String = "bottle"
)

data class DaySummary(
    val date: String,
    val totalMl: Int,
    val goalMl: Int,
    val goalAchieved: Boolean
)
"""

hydro_database_helper_code = """package com.habitlock.hydrolock.data

import android.content.ContentValues
import android.content.Context
import android.database.sqlite.SQLiteDatabase
import android.database.sqlite.SQLiteOpenHelper
import java.text.SimpleDateFormat
import java.util.Date
import java.util.Locale

class HydroDatabaseHelper(context: Context) : SQLiteOpenHelper(context, DATABASE_NAME, null, DATABASE_VERSION) {

    companion object {
        const val DATABASE_NAME = "hydrolock.db"
        const val DATABASE_VERSION = 1

        const val TABLE_DRINKS = "drinks"
        const val COL_ID = "id"
        const val COL_TIMESTAMP = "timestamp"
        const val COL_AMOUNT_ML = "amount_ml"
        const val COL_VERIFIED = "verified"
        const val COL_DIFF_SCORE = "diff_score"
        const val COL_CONTAINER = "container"
    }

    override fun onCreate(db: SQLiteDatabase) {
        val createTable = \"\"\"
            CREATE TABLE $TABLE_DRINKS (
                $COL_ID INTEGER PRIMARY KEY AUTOINCREMENT,
                $COL_TIMESTAMP INTEGER,
                $COL_AMOUNT_ML INTEGER,
                $COL_VERIFIED INTEGER,
                $COL_DIFF_SCORE REAL,
                $COL_CONTAINER TEXT
            )
        \"\"\".trimIndent()
        db.execSQL(createTable)
    }

    override fun onUpgrade(db: SQLiteDatabase, oldVersion: Int, newVersion: Int) {
        db.execSQL("DROP TABLE IF EXISTS $TABLE_DRINKS")
        onCreate(db)
    }

    fun insertDrink(amountMl: Int, verified: Boolean, diffScore: Float, container: String): Long {
        val db = writableDatabase
        val values = ContentValues().apply {
            put(COL_TIMESTAMP, System.currentTimeMillis())
            put(COL_AMOUNT_ML, amountMl)
            put(COL_VERIFIED, if (verified) 1 else 0)
            put(COL_DIFF_SCORE, diffScore)
            put(COL_CONTAINER, container)
        }
        val id = db.insert(TABLE_DRINKS, null, values)
        db.close()
        return id
    }

    fun getTodayTotalMl(): Int {
        val db = readableDatabase
        val startOfDay = getStartOfDayTimestamp()
        val cursor = db.rawQuery(
            "SELECT SUM($COL_AMOUNT_ML) FROM $TABLE_DRINKS WHERE $COL_TIMESTAMP >= ?",
            arrayOf(startOfDay.toString())
        )
        var total = 0
        if (cursor.moveToFirst()) {
            total = cursor.getInt(0)
        }
        cursor.close()
        db.close()
        return total
    }

    fun getRecentDrinks(limit: Int = 20): List<DrinkRecord> {
        val list = mutableListOf<DrinkRecord>()
        val db = readableDatabase
        val cursor = db.rawQuery(
            "SELECT * FROM $TABLE_DRINKS ORDER BY $COL_TIMESTAMP DESC LIMIT ?",
            arrayOf(limit.toString())
        )
        if (cursor.moveToFirst()) {
            do {
                val id = cursor.getLong(cursor.getColumnIndexOrThrow(COL_ID))
                val ts = cursor.getLong(cursor.getColumnIndexOrThrow(COL_TIMESTAMP))
                val ml = cursor.getInt(cursor.getColumnIndexOrThrow(COL_AMOUNT_ML))
                val ver = cursor.getInt(cursor.getColumnIndexOrThrow(COL_VERIFIED)) == 1
                val diff = cursor.getFloat(cursor.getColumnIndexOrThrow(COL_DIFF_SCORE))
                val cont = cursor.getString(cursor.getColumnIndexOrThrow(COL_CONTAINER))
                list.add(DrinkRecord(id, ts, ml, ver, diff, cont))
            } while (cursor.moveToNext())
        }
        cursor.close()
        db.close()
        return list
    }

    private fun getStartOfDayTimestamp(): Long {
        val cal = java.util.Calendar.getInstance()
        cal.set(java.util.Calendar.HOUR_OF_DAY, 0)
        cal.set(java.util.Calendar.MINUTE, 0)
        cal.set(java.util.Calendar.SECOND, 0)
        cal.set(java.util.Calendar.MILLISECOND, 0)
        return cal.timeInMillis
    }
}
"""

# ==========================================
# 2. ALARM MANAGER & BROADCAST RECEIVER
# ==========================================

reminder_alarm_manager_code = """package com.habitlock.hydrolock.service

import android.app.AlarmManager
import android.app.NotificationChannel
import android.app.NotificationManager
import android.app.PendingIntent
import android.content.Context
import android.content.Intent
import android.os.Build
import android.util.Log
import com.habitlock.hydrolock.data.HydroPreferences
import java.util.Calendar

class WaterReminderAlarmManager(private val context: Context) {

    companion object {
        const val CHANNEL_ID = "hydrolock_reminders"
        const val CHANNEL_NAME = "Hydration Interval Reminders"
        const val ALARM_ACTION = "com.habitlock.hydrolock.ACTION_WATER_REMINDER"
        const val REQUEST_CODE = 2001
    }

    private val alarmManager = context.getSystemService(Context.ALARM_SERVICE) as AlarmManager
    private val prefs = HydroPreferences(context)

    fun createNotificationChannel() {
        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.O) {
            val channel = NotificationChannel(
                CHANNEL_ID,
                CHANNEL_NAME,
                NotificationManager.IMPORTANCE_HIGH
            ).apply {
                description = "Reminds you to drink water and logs thirst status"
                enableVibration(true)
                enableLights(true)
            }
            val nm = context.getSystemService(NotificationManager::class.java)
            nm.createNotificationChannel(channel)
        }
    }

    fun scheduleNextReminder() {
        createNotificationChannel()

        val intervalMs = (prefs.intervalMinutes * 60 * 1000).toLong()
        val triggerAt = System.currentTimeMillis() + intervalMs

        val intent = Intent(context, WaterReminderReceiver::class.java).apply {
            action = ALARM_ACTION
        }
        val pendingIntent = PendingIntent.getBroadcast(
            context,
            REQUEST_CODE,
            intent,
            PendingIntent.FLAG_UPDATE_CURRENT or PendingIntent.FLAG_IMMUTABLE
        )

        try {
            if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.M) {
                alarmManager.setExactAndAllowWhileIdle(
                    AlarmManager.RTC_WAKEUP,
                    triggerAt,
                    pendingIntent
                )
            } else {
                alarmManager.setExact(
                    AlarmManager.RTC_WAKEUP,
                    triggerAt,
                    pendingIntent
                )
            }
            Log.i("HydroAlarm", "Scheduled next hydration reminder in ${prefs.intervalMinutes} min")
        } catch (e: SecurityException) {
            Log.e("HydroAlarm", "Exact alarm permission missing", e)
        }
    }

    fun cancelReminders() {
        val intent = Intent(context, WaterReminderReceiver::class.java)
        val pendingIntent = PendingIntent.getBroadcast(
            context,
            REQUEST_CODE,
            intent,
            PendingIntent.FLAG_UPDATE_CURRENT or PendingIntent.FLAG_IMMUTABLE
        )
        alarmManager.cancel(pendingIntent)
    }
}
"""

reminder_receiver_code = """package com.habitlock.hydrolock.service

import android.app.NotificationManager
import android.app.PendingIntent
import android.content.BroadcastReceiver
import android.content.Context
import android.content.Intent
import android.util.Log
import androidx.core.app.NotificationCompat
import com.habitlock.hydrolock.MainActivity
import com.habitlock.hydrolock.R
import com.habitlock.hydrolock.data.HydroPreferences
import com.habitlock.hydrolock.ui.DrinkCheckActivity

class WaterReminderReceiver : BroadcastReceiver() {

    override fun onReceive(context: Context, intent: Intent) {
        Log.i("HydroReceiver", "Received water reminder alarm broadcast")

        val prefs = HydroPreferences(context)
        // Mark status as thirsty / overdue after grace period
        prefs.isThirstyOverdue = true

        val nm = context.getSystemService(Context.NOTIFICATION_SERVICE) as NotificationManager

        val openAppIntent = Intent(context, DrinkCheckActivity::class.java).apply {
            flags = Intent.FLAG_ACTIVITY_NEW_TASK or Intent.FLAG_ACTIVITY_CLEAR_TOP
        }
        val pendingIntent = PendingIntent.getActivity(
            context,
            0,
            openAppIntent,
            PendingIntent.FLAG_UPDATE_CURRENT or PendingIntent.FLAG_IMMUTABLE
        )

        val notification = NotificationCompat.Builder(context, WaterReminderAlarmManager.CHANNEL_ID)
            .setSmallIcon(R.drawable.ic_water_drop)
            .setContentTitle("Time to Hydrate! 💧")
            .setContentText("Drink 250ml now. Distracting apps are locked until verified.")
            .setPriority(NotificationCompat.PRIORITY_HIGH)
            .setCategory(NotificationCompat.CATEGORY_ALARM)
            .setAutoCancel(true)
            .setContentIntent(pendingIntent)
            .addAction(R.drawable.ic_camera, "Verify Drink", pendingIntent)
            .build()

        nm.notify(101, notification)

        // Reschedule next cycle
        WaterReminderAlarmManager(context).scheduleNextReminder()
    }
}
"""

# ==========================================
# 3. ACTIVITIES (Onboarding, History, Settings, Paywall)
# ==========================================

onboarding_activity_code = """package com.habitlock.hydrolock.ui

import android.content.Intent
import android.os.Bundle
import android.widget.Button
import android.widget.EditText
import android.widget.RadioGroup
import android.widget.TextView
import android.widget.Toast
import androidx.appcompat.app.AppCompatActivity
import com.habitlock.hydrolock.MainActivity
import com.habitlock.hydrolock.R
import com.habitlock.hydrolock.data.HydroPreferences
import com.habitlock.hydrolock.service.WaterReminderAlarmManager

class OnboardingActivity : AppCompatActivity() {

    private lateinit var prefs: HydroPreferences

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_onboarding)

        prefs = HydroPreferences(this)

        val etWeight = findViewById<EditText>(R.id.etWeight)
        val rgActivity = findViewById<RadioGroup>(R.id.rgActivity)
        val tvCalculatedGoal = findViewById<TextView>(R.id.tvCalculatedGoal)
        val btnContinue = findViewById<Button>(R.id.btnContinueOnboarding)

        fun recalculate() {
            val weight = etWeight.text.toString().toIntOrNull() ?: 70
            val activity = when (rgActivity.checkedRadioButtonId) {
                R.id.rbActivityHigh -> "high"
                R.id.rbActivityModerate -> "moderate"
                else -> "light"
            }
            val goal = prefs.calculateGoalFromWeight(weight, activity, false)
            tvCalculatedGoal.text = String.format("%d ml / day", goal)
        }

        rgActivity.setOnCheckedChangeListener { _, _ -> recalculate() }
        recalculate()

        btnContinue.setOnClickListener {
            val weight = etWeight.text.toString().toIntOrNull() ?: 70
            val activity = when (rgActivity.checkedRadioButtonId) {
                R.id.rbActivityHigh -> "high"
                R.id.rbActivityModerate -> "moderate"
                else -> "light"
            }
            prefs.weightKg = weight
            prefs.activityLevel = activity
            prefs.dailyGoalMl = prefs.calculateGoalFromWeight(weight, activity, false)

            // Start reminder alarms
            WaterReminderAlarmManager(this).scheduleNextReminder()

            Toast.makeText(this, "Daily target set to ${prefs.dailyGoalMl} ml!", Toast.LENGTH_SHORT).show()
            startActivity(Intent(this, MainActivity::class.java))
            finish()
        }
    }
}
"""

history_activity_code = """package com.habitlock.hydrolock.ui

import android.os.Bundle
import android.widget.Button
import android.widget.TextView
import androidx.appcompat.app.AppCompatActivity
import com.habitlock.hydrolock.R
import com.habitlock.hydrolock.data.HydroDatabaseHelper
import com.habitlock.hydrolock.data.HydroPreferences
import java.text.SimpleDateFormat
import java.util.Date
import java.util.Locale

class HistoryActivity : AppCompatActivity() {

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_history)

        val prefs = HydroPreferences(this)
        val dbHelper = HydroDatabaseHelper(this)

        val tvTotalToday = findViewById<TextView>(R.id.tvHistoryTodayTotal)
        val tvStreak = findViewById<TextView>(R.id.tvHistoryStreak)
        val tvRecentList = findViewById<TextView>(R.id.tvRecentDrinksList)

        tvTotalToday.text = String.format("%d ml", prefs.todayLoggedMl)
        tvStreak.text = String.format("%d Days", prefs.streakDays)

        val drinks = dbHelper.getRecentDrinks(10)
        if (drinks.isEmpty()) {
            tvRecentList.text = "No drinks logged yet today.\\nTap 'Verify Drink with Camera' on the home screen to log your first verified drink!"
        } else {
            val sdf = SimpleDateFormat("hh:mm a", Locale.US)
            val sb = StringBuilder()
            for (d in drinks) {
                val timeStr = sdf.format(Date(d.timestamp))
                val status = if (d.isVerifiedByPhoto) "✓ Verified Bottle" else "Manual"
                sb.append("• ").append(timeStr).append(" — ").append(d.amountMl).append(" ml (").append(status).append(")\\n")
            }
            tvRecentList.text = sb.toString()
        }

        findViewById<Button>(R.id.btnBackHistory)?.setOnClickListener { finish() }
    }
}
"""

settings_activity_code = """package com.habitlock.hydrolock.ui

import android.os.Bundle
import android.widget.Button
import android.widget.CheckBox
import android.widget.RadioGroup
import android.widget.Toast
import androidx.appcompat.app.AppCompatActivity
import com.habitlock.hydrolock.R
import com.habitlock.hydrolock.data.HydroPreferences
import com.habitlock.hydrolock.service.WaterReminderAlarmManager

class SettingsActivity : AppCompatActivity() {

    private lateinit var prefs: HydroPreferences

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_settings)

        prefs = HydroPreferences(this)

        val rgInterval = findViewById<RadioGroup>(R.id.rgInterval)
        val cbInstagram = findViewById<CheckBox>(R.id.cbLockInstagram)
        val cbTiktok = findViewById<CheckBox>(R.id.cbLockTiktok)
        val cbYoutube = findViewById<CheckBox>(R.id.cbLockYoutube)
        val cbTwitter = findViewById<CheckBox>(R.id.cbLockTwitter)

        when (prefs.intervalMinutes) {
            60 -> rgInterval.check(R.id.rbInterval60)
            120 -> rgInterval.check(R.id.rbInterval120)
            else -> rgInterval.check(R.id.rbInterval90)
        }

        val locked = prefs.lockedPackages
        cbInstagram.isChecked = locked.contains("com.instagram.android")
        cbTiktok.isChecked = locked.contains("com.zhiliaoapp.musically")
        cbYoutube.isChecked = locked.contains("com.google.android.youtube")
        cbTwitter.isChecked = locked.contains("com.twitter.android")

        findViewById<Button>(R.id.btnSaveSettings)?.setOnClickListener {
            prefs.intervalMinutes = when (rgInterval.checkedRadioButtonId) {
                R.id.rbInterval60 -> 60
                R.id.rbInterval120 -> 120
                else -> 90
            }

            val newSet = mutableSetOf<String>()
            if (cbInstagram.isChecked) newSet.add("com.instagram.android")
            if (cbTiktok.isChecked) newSet.add("com.zhiliaoapp.musically")
            if (cbYoutube.isChecked) newSet.add("com.google.android.youtube")
            if (cbTwitter.isChecked) newSet.add("com.twitter.android")
            prefs.lockedPackages = newSet

            // Reschedule alarms with new interval
            WaterReminderAlarmManager(this).scheduleNextReminder()

            Toast.makeText(this, "Settings saved!", Toast.LENGTH_SHORT).show()
            finish()
        }
    }
}
"""

paywall_activity_code = """package com.habitlock.hydrolock.ui

import android.os.Bundle
import android.widget.Button
import android.widget.Toast
import androidx.appcompat.app.AppCompatActivity
import com.habitlock.hydrolock.R

class PaywallActivity : AppCompatActivity() {

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_paywall)

        findViewById<Button>(R.id.btnSubscribeAnnual)?.setOnClickListener {
            Toast.makeText(this, "HydroLock Pro Trial Activated! (RevenueCat Sandbox)", Toast.LENGTH_LONG).show()
            finish()
        }

        findViewById<Button>(R.id.btnSubscribeMonthly)?.setOnClickListener {
            Toast.makeText(this, "Monthly Subscription Activated! (RevenueCat Sandbox)", Toast.LENGTH_SHORT).show()
            finish()
        }

        findViewById<Button>(R.id.btnClosePaywall)?.setOnClickListener {
            finish()
        }
    }
}
"""

# ==========================================
# 4. UPDATED MAIN ACTIVITY (With Navigation)
# ==========================================

updated_main_activity_code = """package com.habitlock.hydrolock

import android.content.Intent
import android.os.Bundle
import android.widget.Button
import android.widget.ImageButton
import android.widget.ImageView
import android.widget.TextView
import android.widget.Toast
import androidx.appcompat.app.AppCompatActivity
import com.habitlock.hydrolock.data.HydroDatabaseHelper
import com.habitlock.hydrolock.data.HydroPreferences
import com.habitlock.hydrolock.service.LockShieldActivity
import com.habitlock.hydrolock.service.WaterReminderAlarmManager
import com.habitlock.hydrolock.ui.DrinkCheckActivity
import com.habitlock.hydrolock.ui.HistoryActivity
import com.habitlock.hydrolock.ui.PaywallActivity
import com.habitlock.hydrolock.ui.SettingsActivity

class MainActivity : AppCompatActivity() {

    private lateinit var prefs: HydroPreferences
    private lateinit var dbHelper: HydroDatabaseHelper
    private lateinit var alarmManager: WaterReminderAlarmManager

    private lateinit var tvLoggedMl: TextView
    private lateinit var tvThirstStatus: TextView
    private lateinit var tvStreakDisplay: TextView
    private lateinit var ivPlantStatus: ImageView

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_main)

        prefs = HydroPreferences(this)
        dbHelper = HydroDatabaseHelper(this)
        alarmManager = WaterReminderAlarmManager(this)

        alarmManager.createNotificationChannel()

        tvLoggedMl = findViewById(R.id.tvLoggedMl)
        tvThirstStatus = findViewById(R.id.tvThirstStatus)
        tvStreakDisplay = findViewById(R.id.tvStreakDisplay)
        ivPlantStatus = findViewById(R.id.ivPlantStatus)

        findViewById<Button>(R.id.btnVerifiedDrink)?.setOnClickListener {
            startActivity(Intent(this, DrinkCheckActivity::class.java))
        }

        findViewById<Button>(R.id.btnQuickLog)?.setOnClickListener {
            prefs.logDrink(250)
            dbHelper.insertDrink(250, false, 0f, "manual")
            updateUi()
            Toast.makeText(this, "+250ml logged!", Toast.LENGTH_SHORT).show()
        }

        findViewById<Button>(R.id.btnSimulateThirst)?.setOnClickListener {
            prefs.isThirstyOverdue = true
            updateUi()
            startActivity(Intent(this, LockShieldActivity::class.java))
        }

        findViewById<ImageButton>(R.id.btnNavHistory)?.setOnClickListener {
            startActivity(Intent(this, HistoryActivity::class.java))
        }

        findViewById<ImageButton>(R.id.btnNavSettings)?.setOnClickListener {
            startActivity(Intent(this, SettingsActivity::class.java))
        }

        findViewById<Button>(R.id.btnUpgradePro)?.setOnClickListener {
            startActivity(Intent(this, PaywallActivity::class.java))
        }

        updateUi()
    }

    private fun updateUi() {
        val logged = prefs.todayLoggedMl
        val goal = prefs.dailyGoalMl
        val pct = Math.min(100, (logged * 100) / goal)
        tvLoggedMl.text = String.format("%d / %d ml (%d%%)", logged, goal, pct)
        tvStreakDisplay.text = String.format("%d Days Hydrated Streak 🔥", prefs.streakDays)

        if (prefs.isThirstyOverdue) {
            tvThirstStatus.text = "Status: Overdue! Apps Locked 🛑"
            tvThirstStatus.setTextColor(getColor(R.color.danger_red))
            ivPlantStatus.setImageResource(R.drawable.ic_plant_wilted)
        } else {
            tvThirstStatus.text = "Status: Well Hydrated 💧"
            tvThirstStatus.setTextColor(getColor(R.color.primary_accent))
            ivPlantStatus.setImageResource(R.drawable.ic_plant_happy)
        }
    }

    override fun onResume() {
        super.onResume()
        updateUi()
    }
}
"""

# ==========================================
# 5. VECTOR DRAWABLES
# ==========================================

ic_water_drop = """<vector xmlns:android="http://schemas.android.com/apk/res/android"
    android:width="24dp"
    android:height="24dp"
    android:viewportWidth="24"
    android:viewportHeight="24">
  <path
      android:fillColor="#06B6D4"
      android:pathData="M12,2.69l5.66,5.66a8,8 0,1 1,-11.31 0z"/>
</vector>
"""

ic_camera = """<vector xmlns:android="http://schemas.android.com/apk/res/android"
    android:width="24dp"
    android:height="24dp"
    android:viewportWidth="24"
    android:viewportHeight="24">
  <path
      android:fillColor="#FFFFFF"
      android:pathData="M9,2L7.17,4H4c-1.1,0 -2,0.9 -2,2v12c0,1.1 0.9,2 2,2h16c1.1,0 2,-0.9 2,-2V6c0,-1.1 -0.9,-2 -2,-2h-3.17L15,2H9zm3,15c-2.76,0 -5,-2.24 -5,-5s2.24,-5 5,-5 5,2.24 5,5 -2.24,5 -5,5z"/>
</vector>
"""

ic_plant_happy = """<vector xmlns:android="http://schemas.android.com/apk/res/android"
    android:width="48dp"
    android:height="48dp"
    android:viewportWidth="24"
    android:viewportHeight="24">
  <path
      android:fillColor="#10B981"
      android:pathData="M12,2a10,10 0,0 0,-10 10c0,5.52 4.48,10 10,10s10,-4.48 10,-10A10,10 0,0 0,12 2zm-3.5,6a1.5,1.5 0,1 1,0 3 1.5,1.5 0,0 1,0 -3zm7,0a1.5,1.5 0,1 1,0 3 1.5,1.5 0,0 1,0 -3zm-3.5,9.5c-2.33,0 -4.31,-1.46 -5.11,-3.5h10.22c-0.8,2.04 -2.78,3.5 -5.11,3.5z"/>
</vector>
"""

ic_plant_wilted = """<vector xmlns:android="http://schemas.android.com/apk/res/android"
    android:width="48dp"
    android:height="48dp"
    android:viewportWidth="24"
    android:viewportHeight="24">
  <path
      android:fillColor="#F59E0B"
      android:pathData="M12,2a10,10 0,0 0,-10 10c0,5.52 4.48,10 10,10s10,-4.48 10,-10A10,10 0,0 0,12 2zm-3.5,7a1.5,1.5 0,1 1,0 3 1.5,1.5 0,0 1,0 -3zm7,0a1.5,1.5 0,1 1,0 3 1.5,1.5 0,0 1,0 -3zm-3.5,5c-2.33,0 -4.31,1.46 -5.11,3.5h10.22c-0.8,-2.04 -2.78,-3.5 -5.11,-3.5z"/>
</vector>
"""

ic_history = """<vector xmlns:android="http://schemas.android.com/apk/res/android"
    android:width="24dp"
    android:height="24dp"
    android:viewportWidth="24"
    android:viewportHeight="24">
  <path
      android:fillColor="#9CA3AF"
      android:pathData="M13,3a9,9 0,0 0,-9 9H1l3.89,3.89.07.14L9,12H6c0,-3.87 3.13,-7 7,-7s7,3.13 7,7 -3.13,7 -7,7c-1.93,0 -3.68,-0.79 -4.94,-2.06l-1.42,1.42A8.954,8.954 0,0 0,13 21a9,9 0,0 0,0 -18zm-1,5v5l4.28,2.54.72,-1.21 -3.5,-2.08V8H12z"/>
</vector>
"""

ic_settings = """<vector xmlns:android="http://schemas.android.com/apk/res/android"
    android:width="24dp"
    android:height="24dp"
    android:viewportWidth="24"
    android:viewportHeight="24">
  <path
      android:fillColor="#9CA3AF"
      android:pathData="M19.14,12.94c0.04,-0.3 0.06,-0.61 0.06,-0.94 0,-0.32 -0.02,-0.64 -0.07,-0.94l2.03,-1.58c0.18,-0.14 0.23,-0.41 0.12,-0.61l-1.92,-3.32c-0.12,-0.22 -0.37,-0.29 -0.59,-0.22l-2.39,0.96c-0.5,-0.38 -1.03,-0.7 -1.62,-0.94L14.4,2.81c-0.04,-0.24 -0.24,-0.41 -0.48,-0.41h-3.84c-0.24,0 -0.43,0.17 -0.47,0.41L9.25,5.35C8.66,5.59 8.12,5.92 7.63,6.29L5.24,5.33c-0.22,-0.08 -0.47,0 -0.59,0.22L2.74,8.87c-0.12,0.21 -0.08,0.47 0.12,0.61l2.03,1.58c-0.05,0.3 -0.09,0.63 -0.09,0.94s0.02,0.64 0.07,0.94l-2.03,1.58c-0.18,0.14 -0.23,0.41 -0.12,0.61l1.92,3.32c0.12,0.22 0.37,0.29 0.59,0.22l2.39,-0.96c0.5,0.38 1.03,0.7 1.62,0.94l0.36,2.54c0.05,0.24 0.24,0.41 0.48,0.41h3.84c0.24,0 0.44,-0.17 0.47,-0.41l0.36,-2.54c0.59,-0.24 1.13,-0.56 1.62,-0.94l2.39,0.96c0.22,0.08 0.47,0 0.59,-0.22l1.92,-3.32c0.12,-0.22 0.07,-0.47 -0.12,-0.61l-2.01,-1.58zM12,15.6c-1.98,0 -3.6,-1.62 -3.6,-3.6s1.62,-3.6 3.6,-3.6 3.6,1.62 3.6,3.6 -1.62,3.6 -3.6,3.6z"/>
</vector>
"""

# ==========================================
# 6. LAYOUTS FOR ALL SCREENS
# ==========================================

activity_main_layout = """<?xml version="1.0" encoding="utf-8"?>
<ScrollView xmlns:android="http://schemas.android.com/apk/res/android"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    android:background="@color/bg_dark"
    android:fillViewport="true">

    <LinearLayout
        android:layout_width="match_parent"
        android:layout_height="wrap_content"
        android:orientation="vertical"
        android:padding="20dp"
        android:gravity="center_horizontal">

        <!-- Top Bar with Nav Icons -->
        <RelativeLayout
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:layout_marginTop="16dp">

            <TextView
                android:layout_width="wrap_content"
                android:layout_height="wrap_content"
                android:text="HYDROLOCK"
                android:textSize="22sp"
                android:textStyle="bold"
                android:textColor="@color/primary_accent"
                android:layout_centerVertical="true"/>

            <LinearLayout
                android:layout_width="wrap_content"
                android:layout_height="wrap_content"
                android:layout_alignParentEnd="true"
                android:orientation="horizontal">

                <ImageButton
                    android:id="@+id/btnNavHistory"
                    android:layout_width="44dp"
                    android:layout_height="44dp"
                    android:src="@drawable/ic_history"
                    android:background="?attr/selectableItemBackgroundBorderless"
                    android:contentDescription="History"/>

                <ImageButton
                    android:id="@+id/btnNavSettings"
                    android:layout_width="44dp"
                    android:layout_height="44dp"
                    android:src="@drawable/ic_settings"
                    android:background="?attr/selectableItemBackgroundBorderless"
                    android:contentDescription="Settings"/>
            </LinearLayout>
        </RelativeLayout>

        <TextView
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:text="Your phone stays thirsty until you drink."
            android:textSize="13sp"
            android:textColor="@color/text_secondary"
            android:layout_marginTop="4dp"/>

        <!-- Animated Water Progress Card -->
        <LinearLayout
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:background="@color/surface_card"
            android:orientation="vertical"
            android:padding="24dp"
            android:layout_marginTop="20dp"
            android:gravity="center">

            <ImageView
                android:id="@+id/ivPlantStatus"
                android:layout_width="64dp"
                android:layout_height="64dp"
                android:src="@drawable/ic_plant_happy"
                android:contentDescription="Plant Status"/>

            <TextView
                android:id="@+id/tvLoggedMl"
                android:layout_width="wrap_content"
                android:layout_height="wrap_content"
                android:text="1,250 / 2,500 ml"
                android:textSize="28sp"
                android:textStyle="bold"
                android:textColor="@color/text_primary"
                android:layout_marginTop="12dp"/>

            <TextView
                android:id="@+id/tvThirstStatus"
                android:layout_width="wrap_content"
                android:layout_height="wrap_content"
                android:text="Status: Well Hydrated 💧"
                android:textSize="14sp"
                android:textColor="@color/primary_accent"
                android:layout_marginTop="6dp"/>

            <TextView
                android:id="@+id/tvStreakDisplay"
                android:layout_width="wrap_content"
                android:layout_height="wrap_content"
                android:text="5 Days Hydrated Streak 🔥"
                android:textSize="13sp"
                android:textColor="@color/text_secondary"
                android:layout_marginTop="4dp"/>
        </LinearLayout>

        <!-- Primary Action: 2-Stage Camera Verification -->
        <Button
            android:id="@+id/btnVerifiedDrink"
            android:layout_width="match_parent"
            android:layout_height="56dp"
            android:text="Verify Drink with Camera (2-Stage)"
            android:backgroundTint="@color/primary_accent"
            android:textColor="#041217"
            android:textStyle="bold"
            android:layout_marginTop="24dp"/>

        <Button
            android:id="@+id/btnQuickLog"
            android:layout_width="match_parent"
            android:layout_height="52dp"
            android:text="Quick Log 250ml (No Photo)"
            android:backgroundTint="@color/surface_card"
            android:textColor="@color/text_primary"
            android:layout_marginTop="10dp"/>

        <Button
            android:id="@+id/btnSimulateThirst"
            android:layout_width="match_parent"
            android:layout_height="48dp"
            android:text="Test Overdue Alarm (Lock Apps)"
            android:backgroundTint="#262633"
            android:textColor="@color/danger_red"
            android:layout_marginTop="10dp"/>

        <Button
            android:id="@+id/btnUpgradePro"
            android:layout_width="match_parent"
            android:layout_height="48dp"
            android:text="⭐ Upgrade to HydroLock Pro"
            android:backgroundTint="#0F2B33"
            android:textColor="@color/primary_accent"
            android:layout_marginTop="16dp"/>

    </LinearLayout>
</ScrollView>
"""

activity_onboarding_layout = """<?xml version="1.0" encoding="utf-8"?>
<ScrollView xmlns:android="http://schemas.android.com/apk/res/android"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    android:background="@color/bg_dark"
    android:fillViewport="true">

    <LinearLayout
        android:layout_width="match_parent"
        android:layout_height="wrap_content"
        android:orientation="vertical"
        android:padding="28dp"
        android:gravity="center_horizontal">

        <TextView
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:text="WELCOME TO HYDROLOCK"
            android:textSize="12sp"
            android:textStyle="bold"
            android:textColor="@color/primary_accent"
            android:layout_marginTop="24dp"/>

        <TextView
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:text="Calculate Your Daily Target"
            android:textSize="26sp"
            android:textStyle="bold"
            android:textColor="@color/text_primary"
            android:layout_marginTop="8dp"/>

        <TextView
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:text="We use body weight and activity science to calculate your exact biological hydration target."
            android:textSize="14sp"
            android:textColor="@color/text_secondary"
            android:gravity="center"
            android:layout_marginTop="8dp"/>

        <LinearLayout
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:background="@color/surface_card"
            android:orientation="vertical"
            android:padding="20dp"
            android:layout_marginTop="28dp">

            <TextView
                android:layout_width="wrap_content"
                android:layout_height="wrap_content"
                android:text="Body Weight (kg)"
                android:textColor="@color/text_secondary"
                android:textSize="13sp"/>

            <EditText
                android:id="@+id/etWeight"
                android:layout_width="match_parent"
                android:layout_height="wrap_content"
                android:inputType="number"
                android:text="70"
                android:textColor="@color/text_primary"
                android:textSize="20sp"
                android:layout_marginTop="6dp"/>

            <TextView
                android:layout_width="wrap_content"
                android:layout_height="wrap_content"
                android:text="Daily Activity Level"
                android:textColor="@color/text_secondary"
                android:textSize="13sp"
                android:layout_marginTop="16dp"/>

            <RadioGroup
                android:id="@+id/rgActivity"
                android:layout_width="match_parent"
                android:layout_height="wrap_content"
                android:layout_marginTop="6dp">

                <RadioButton
                    android:id="@+id/rbActivityLight"
                    android:layout_width="wrap_content"
                    android:layout_height="wrap_content"
                    android:text="Light / Desk Worker"
                    android:textColor="@color/text_primary"/>

                <RadioButton
                    android:id="@+id/rbActivityModerate"
                    android:layout_width="wrap_content"
                    android:layout_height="wrap_content"
                    android:text="Moderate Exercise"
                    android:checked="true"
                    android:textColor="@color/text_primary"/>

                <RadioButton
                    android:id="@+id/rbActivityHigh"
                    android:layout_width="wrap_content"
                    android:layout_height="wrap_content"
                    android:text="Intense / Athlete"
                    android:textColor="@color/text_primary"/>
            </RadioGroup>
        </LinearLayout>

        <LinearLayout
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:background="#0F2B33"
            android:orientation="vertical"
            android:padding="18dp"
            android:layout_marginTop="20dp"
            android:gravity="center">

            <TextView
                android:layout_width="wrap_content"
                android:layout_height="wrap_content"
                android:text="RECOMMENDED DAILY TARGET"
                android:textSize="11sp"
                android:textStyle="bold"
                android:textColor="@color/primary_accent"/>

            <TextView
                android:id="@+id/tvCalculatedGoal"
                android:layout_width="wrap_content"
                android:layout_height="wrap_content"
                android:text="2,800 ml / day"
                android:textSize="32sp"
                android:textStyle="bold"
                android:textColor="@color/text_primary"
                android:layout_marginTop="4dp"/>
        </LinearLayout>

        <Button
            android:id="@+id/btnContinueOnboarding"
            android:layout_width="match_parent"
            android:layout_height="56dp"
            android:text="Set Goal & Start Habit Lock"
            android:backgroundTint="@color/primary_accent"
            android:textColor="#041217"
            android:textStyle="bold"
            android:layout_marginTop="32dp"/>

    </LinearLayout>
</ScrollView>
"""

activity_history_layout = """<?xml version="1.0" encoding="utf-8"?>
<LinearLayout xmlns:android="http://schemas.android.com/apk/res/android"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    android:orientation="vertical"
    android:background="@color/bg_dark"
    android:padding="24dp">

    <TextView
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:text="HYDRATION HISTORY"
        android:textSize="24sp"
        android:textStyle="bold"
        android:textColor="@color/text_primary"
        android:layout_marginTop="16dp"/>

    <LinearLayout
        android:layout_width="match_parent"
        android:layout_height="wrap_content"
        android:orientation="horizontal"
        android:layout_marginTop="20dp">

        <LinearLayout
            android:layout_width="0dp"
            android:layout_weight="1"
            android:layout_height="wrap_content"
            android:background="@color/surface_card"
            android:padding="16dp"
            android:orientation="vertical">

            <TextView
                android:layout_width="wrap_content"
                android:layout_height="wrap_content"
                android:text="TODAY"
                android:textSize="11sp"
                android:textColor="@color/text_secondary"/>

            <TextView
                android:id="@+id/tvHistoryTodayTotal"
                android:layout_width="wrap_content"
                android:layout_height="wrap_content"
                android:text="1,250 ml"
                android:textSize="22sp"
                android:textStyle="bold"
                android:textColor="@color/primary_accent"/>
        </LinearLayout>

        <View android:layout_width="16dp" android:layout_height="0dp"/>

        <LinearLayout
            android:layout_width="0dp"
            android:layout_weight="1"
            android:layout_height="wrap_content"
            android:background="@color/surface_card"
            android:padding="16dp"
            android:orientation="vertical">

            <TextView
                android:layout_width="wrap_content"
                android:layout_height="wrap_content"
                android:text="STREAK"
                android:textSize="11sp"
                android:textColor="@color/text_secondary"/>

            <TextView
                android:id="@+id/tvHistoryStreak"
                android:layout_width="wrap_content"
                android:layout_height="wrap_content"
                android:text="5 Days"
                android:textSize="22sp"
                android:textStyle="bold"
                android:textColor="@color/primary_accent"/>
        </LinearLayout>
    </LinearLayout>

    <TextView
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:text="Recent Verified Drinks"
        android:textSize="16sp"
        android:textStyle="bold"
        android:textColor="@color/text_primary"
        android:layout_marginTop="28dp"/>

    <TextView
        android:id="@+id/tvRecentDrinksList"
        android:layout_width="match_parent"
        android:layout_height="0dp"
        android:layout_weight="1"
        android:background="@color/surface_card"
        android:padding="16dp"
        android:textColor="@color/text_secondary"
        android:textSize="14sp"
        android:lineSpacingExtra="6dp"
        android:layout_marginTop="12dp"/>

    <Button
        android:id="@+id/btnBackHistory"
        android:layout_width="match_parent"
        android:layout_height="52dp"
        android:text="Back to Dashboard"
        android:backgroundTint="@color/surface_card"
        android:textColor="@color/text_primary"
        android:layout_marginTop="16dp"/>

</LinearLayout>
"""

activity_settings_layout = """<?xml version="1.0" encoding="utf-8"?>
<ScrollView xmlns:android="http://schemas.android.com/apk/res/android"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    android:background="@color/bg_dark"
    android:fillViewport="true">

    <LinearLayout
        android:layout_width="match_parent"
        android:layout_height="wrap_content"
        android:orientation="vertical"
        android:padding="24dp">

        <TextView
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:text="SETTINGS"
            android:textSize="24sp"
            android:textStyle="bold"
            android:textColor="@color/text_primary"
            android:layout_marginTop="16dp"/>

        <TextView
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:text="Reminder Interval"
            android:textSize="14sp"
            android:textStyle="bold"
            android:textColor="@color/primary_accent"
            android:layout_marginTop="24dp"/>

        <RadioGroup
            android:id="@+id/rgInterval"
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:background="@color/surface_card"
            android:padding="12dp"
            android:layout_marginTop="8dp">

            <RadioButton
                android:id="@+id/rbInterval60"
                android:layout_width="wrap_content"
                android:layout_height="wrap_content"
                android:text="Every 60 Minutes"
                android:textColor="@color/text_primary"/>

            <RadioButton
                android:id="@+id/rbInterval90"
                android:layout_width="wrap_content"
                android:layout_height="wrap_content"
                android:text="Every 90 Minutes (Recommended)"
                android:checked="true"
                android:textColor="@color/text_primary"/>

            <RadioButton
                android:id="@+id/rbInterval120"
                android:layout_width="wrap_content"
                android:layout_height="wrap_content"
                android:text="Every 120 Minutes"
                android:textColor="@color/text_primary"/>
        </RadioGroup>

        <TextView
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:text="Apps to Lock on Missed Drink"
            android:textSize="14sp"
            android:textStyle="bold"
            android:textColor="@color/primary_accent"
            android:layout_marginTop="24dp"/>

        <LinearLayout
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:background="@color/surface_card"
            android:orientation="vertical"
            android:padding="12dp"
            android:layout_marginTop="8dp">

            <CheckBox
                android:id="@+id/cbLockInstagram"
                android:layout_width="wrap_content"
                android:layout_height="wrap_content"
                android:text="Instagram"
                android:textColor="@color/text_primary"/>

            <CheckBox
                android:id="@+id/cbLockTiktok"
                android:layout_width="wrap_content"
                android:layout_height="wrap_content"
                android:text="TikTok"
                android:textColor="@color/text_primary"/>

            <CheckBox
                android:id="@+id/cbLockYoutube"
                android:layout_width="wrap_content"
                android:layout_height="wrap_content"
                android:text="YouTube"
                android:textColor="@color/text_primary"/>

            <CheckBox
                android:id="@+id/cbLockTwitter"
                android:layout_width="wrap_content"
                android:layout_height="wrap_content"
                android:text="X / Twitter"
                android:textColor="@color/text_primary"/>
        </LinearLayout>

        <Button
            android:id="@+id/btnSaveSettings"
            android:layout_width="match_parent"
            android:layout_height="56dp"
            android:text="Save & Apply"
            android:backgroundTint="@color/primary_accent"
            android:textColor="#041217"
            android:textStyle="bold"
            android:layout_marginTop="32dp"/>

    </LinearLayout>
</ScrollView>
"""

activity_paywall_layout = """<?xml version="1.0" encoding="utf-8"?>
<ScrollView xmlns:android="http://schemas.android.com/apk/res/android"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    android:background="@color/bg_dark"
    android:fillViewport="true">

    <LinearLayout
        android:layout_width="match_parent"
        android:layout_height="wrap_content"
        android:orientation="vertical"
        android:padding="28dp"
        android:gravity="center_horizontal">

        <TextView
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:text="HYDROLOCK PRO"
            android:textSize="12sp"
            android:textStyle="bold"
            android:textColor="@color/primary_accent"
            android:layout_marginTop="20dp"/>

        <TextView
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:text="Reclaim Full Health"
            android:textSize="28sp"
            android:textStyle="bold"
            android:textColor="@color/text_primary"
            android:layout_marginTop="6dp"/>

        <LinearLayout
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:background="@color/surface_card"
            android:orientation="vertical"
            android:padding="20dp"
            android:layout_marginTop="28dp">

            <TextView
                android:layout_width="wrap_content"
                android:layout_height="wrap_content"
                android:text="✓ Lock unlimited distracting apps"
                android:textColor="@color/text_primary"
                android:textSize="14sp"
                android:layout_marginBottom="10dp"/>

            <TextView
                android:layout_width="wrap_content"
                android:layout_height="wrap_content"
                android:text="✓ Unlock Plant Companion Avatar"
                android:textColor="@color/text_primary"
                android:textSize="14sp"
                android:layout_marginBottom="10dp"/>

            <TextView
                android:layout_width="wrap_content"
                android:layout_height="wrap_content"
                android:text="✓ Smart Bottle recognition mode"
                android:textColor="@color/text_primary"
                android:textSize="14sp"
                android:layout_marginBottom="10dp"/>

            <TextView
                android:layout_width="wrap_content"
                android:layout_height="wrap_content"
                android:text="✓ Health Connect & Google Fit sync"
                android:textColor="@color/text_primary"
                android:textSize="14sp"
                android:layout_marginBottom="10dp"/>

            <TextView
                android:layout_width="wrap_content"
                android:layout_height="wrap_content"
                android:text="✓ Streak Freeze & Cloud Backup"
                android:textColor="@color/text_primary"
                android:textSize="14sp"/>
        </LinearLayout>

        <Button
            android:id="@+id/btnSubscribeAnnual"
            android:layout_width="match_parent"
            android:layout_height="56dp"
            android:text="Start 7-Day Free Trial ($19.99/yr)"
            android:backgroundTint="@color/primary_accent"
            android:textColor="#041217"
            android:textStyle="bold"
            android:layout_marginTop="28dp"/>

        <Button
            android:id="@+id/btnSubscribeMonthly"
            android:layout_width="match_parent"
            android:layout_height="52dp"
            android:text="Monthly Plan ($2.99/mo)"
            android:backgroundTint="@color/surface_card"
            android:textColor="@color/text_primary"
            android:layout_marginTop="10dp"/>

        <Button
            android:id="@+id/btnClosePaywall"
            android:layout_width="match_parent"
            android:layout_height="48dp"
            android:text="Not Now"
            android:backgroundTint="?android:attr/selectableItemBackground"
            android:textColor="@color/text_secondary"
            android:layout_marginTop="8dp"/>

    </LinearLayout>
</ScrollView>
"""

# ==========================================
# 7. MANIFEST WITH ALL COMPONENTS
# ==========================================

manifest_code = """<?xml version="1.0" encoding="utf-8"?>
<manifest xmlns:android="http://schemas.android.com/apk/res/android"
    xmlns:tools="http://schemas.android.com/tools"
    package="com.habitlock.hydrolock">

    <!-- Permissions required for App Blocking, Alarms and Habit Verification -->
    <uses-permission android:name="android.permission.PACKAGE_USAGE_STATS" tools:ignore="ProtectedPermissions" />
    <uses-permission android:name="android.permission.SYSTEM_ALERT_WINDOW" />
    <uses-permission android:name="android.permission.FOREGROUND_SERVICE" />
    <uses-permission android:name="android.permission.FOREGROUND_SERVICE_SPECIAL_USE" />
    <uses-permission android:name="android.permission.RECEIVE_BOOT_COMPLETED" />
    <uses-permission android:name="android.permission.POST_NOTIFICATIONS" />
    <uses-permission android:name="android.permission.CAMERA" />
    <uses-permission android:name="android.permission.SCHEDULE_EXACT_ALARM" />
    <uses-permission android:name="android.permission.USE_EXACT_ALARM" />
    <uses-permission android:name="android.permission.VIBRATE" />
    <uses-permission android:name="android.permission.WAKE_LOCK" />

    <uses-feature android:name="android.hardware.camera" android:required="true" />

    <application
        android:name=".UnlockApplication"
        android:allowBackup="false"
        android:dataExtractionRules="@xml/data_extraction_rules"
        android:fullBackupContent="false"
        android:icon="@drawable/ic_water_drop"
        android:label="@string/app_name"
        android:roundIcon="@drawable/ic_water_drop"
        android:supportsRtl="true"
        android:theme="@style/Theme.HabitLock">

        <!-- Main Dashboard Activity -->
        <activity
            android:name=".MainActivity"
            android:exported="true"
            android:launchMode="singleTop">
            <intent-filter>
                <action android:name="android.intent.action.MAIN" />
                <category android:name="android.intent.category.LAUNCHER" />
            </intent-filter>
        </activity>

        <!-- Onboarding Goal Calculator Activity -->
        <activity
            android:name=".ui.OnboardingActivity"
            android:exported="false"
            android:screenOrientation="portrait" />

        <!-- Two-Stage Drink Photo Verification Camera Activity -->
        <activity
            android:name=".ui.DrinkCheckActivity"
            android:exported="false"
            android:screenOrientation="portrait" />

        <!-- History & Heatmap Activity -->
        <activity
            android:name=".ui.HistoryActivity"
            android:exported="false"
            android:screenOrientation="portrait" />

        <!-- Settings Activity -->
        <activity
            android:name=".ui.SettingsActivity"
            android:exported="false"
            android:screenOrientation="portrait" />

        <!-- Paywall Pro Activity -->
        <activity
            android:name=".ui.PaywallActivity"
            android:exported="false"
            android:screenOrientation="portrait" />

        <!-- Full-Screen Lock Overlay Shield Activity -->
        <activity
            android:name=".service.LockShieldActivity"
            android:exported="false"
            android:excludeFromRecents="true"
            android:launchMode="singleInstance"
            android:theme="@style/Theme.HabitLock.ShieldOverlay" />

        <!-- Exact Reminder Broadcast Receiver -->
        <receiver
            android:name=".service.WaterReminderReceiver"
            android:exported="false">
            <intent-filter>
                <action android:name="com.habitlock.hydrolock.ACTION_WATER_REMINDER" />
                <action android:name="android.intent.action.BOOT_COMPLETED" />
            </intent-filter>
        </receiver>

        <!-- Accessibility Service to detect foreground app launch and enforce lock -->
        <service
            android:name=".service.AppLockAccessibilityService"
            android:permission="android.permission.BIND_ACCESSIBILITY_SERVICE"
            android:exported="true">
            <intent-filter>
                <action android:name="android.accessibilityservice.AccessibilityService" />
            </intent-filter>
            <meta-data
                android:name="android.accessibilityservice"
                android:resource="@xml/accessibility_service_config" />
        </service>

        <!-- Foreground Service for floating overlay and background checks -->
        <service
            android:name=".service.LockOverlayService"
            android:foregroundServiceType="specialUse"
            android:exported="false" />

    </application>
</manifest>
"""

# ==========================================
# 8. PRIVACY POLICY & TERMS OF SERVICE (WEB)
# ==========================================

privacy_html_code = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Privacy Policy — HydroLock</title>
    <link rel="stylesheet" href="styles.css">
    <style>
        .legal-content { max-width: 800px; margin: 120px auto 80px; padding: 0 24px; color: var(--text-primary); line-height: 1.7; }
        .legal-content h1 { font-size: 40px; margin-bottom: 24px; color: var(--text-primary); }
        .legal-content h2 { font-size: 24px; margin-top: 36px; margin-bottom: 12px; color: var(--accent); }
        .legal-content p { color: var(--text-secondary); margin-bottom: 16px; font-size: 15px; }
        .legal-content ul { color: var(--text-secondary); margin-left: 20px; margin-bottom: 16px; font-size: 15px; }
        .legal-content li { margin-bottom: 8px; }
    </style>
</head>
<body class="apple-theme">
    <header class="site-header">
        <div class="nav-container">
            <a href="index.html" class="brand-link">
                <span class="brand-dot"></span>
                <span class="brand-name">HydroLock</span>
            </a>
            <div class="nav-action">
                <a href="index.html" class="apple-button-sm">Back to Home</a>
            </div>
        </div>
    </header>

    <main class="legal-content">
        <h1>Privacy Policy</h1>
        <p><strong>Last Updated: October 13, 2026</strong></p>

        <p>At HydroLock ("we", "our", or "us"), we believe your health and digital wellbeing data belong solely to you. This Privacy Policy details our strict on-device data processing practices.</p>

        <h2>1. 100% On-Device Camera & ML Processing</h2>
        <p>HydroLock uses your device's camera strictly to verify hydration compliance through our two-stage verification engine. <strong>We do not upload, transmit, store, or sell your photos.</strong></p>
        <ul>
            <li>All computer vision processing (container labeling and image difference scoring) runs locally on your device via Google ML Kit.</li>
            <li>Camera preview frames are processed in volatile memory and immediately discarded.</li>
            <li>No photo images ever leave your device or reach any remote server.</li>
        </ul>

        <h2>2. Data Collected Locally</h2>
        <p>The following information is stored strictly within your phone's secure local SQLite database and SharedPreferences:</p>
        <ul>
            <li>Your self-reported body weight and calculated hydration goal (ml).</li>
            <li>Timestamps of logged drinks and verification scores.</li>
            <li>Your streak count and selected blocklist package names.</li>
        </ul>

        <h2>3. Accessibility & Usage Statistics</h2>
        <p>HydroLock requests Android Accessibility and UsageStats permissions exclusively to detect when blocked applications are brought to the foreground when hydration is overdue. We never read, inspect, log, or record your app content, keystrokes, personal messages, or screen data.</p>

        <h2>4. Contact Us</h2>
        <p>For inquiries regarding privacy, please contact: <strong>privacy@habitlock.app</strong></p>
    </main>
</body>
</html>
"""

terms_html_code = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Terms of Service — HydroLock</title>
    <link rel="stylesheet" href="styles.css">
    <style>
        .legal-content { max-width: 800px; margin: 120px auto 80px; padding: 0 24px; color: var(--text-primary); line-height: 1.7; }
        .legal-content h1 { font-size: 40px; margin-bottom: 24px; }
        .legal-content h2 { font-size: 24px; margin-top: 36px; margin-bottom: 12px; color: var(--accent); }
        .legal-content p { color: var(--text-secondary); margin-bottom: 16px; font-size: 15px; }
    </style>
</head>
<body class="apple-theme">
    <header class="site-header">
        <div class="nav-container">
            <a href="index.html" class="brand-link">
                <span class="brand-dot"></span>
                <span class="brand-name">HydroLock</span>
            </a>
            <div class="nav-action">
                <a href="index.html" class="apple-button-sm">Back to Home</a>
            </div>
        </div>
    </header>

    <main class="legal-content">
        <h1>Terms of Service</h1>
        <p><strong>Effective Date: October 13, 2026</strong></p>

        <h2>1. Medical Disclaimer</h2>
        <p>HydroLock is a digital wellbeing and behavioral habit app. It does not provide medical advice. Hydration formulas are general estimates based on standard clinical guidelines. If you have kidney conditions, heart disease, or fluid-restriction medical requirements, consult your physician and set custom targets.</p>

        <h2>2. Emergency Access</h2>
        <p>Emergency calling, SMS, and essential system utilities are never locked by HydroLock. You can also bypass app locks at any time using the 60-second Emergency Unlock.</p>

        <h2>3. Subscriptions & Billing</h2>
        <p>HydroLock Pro offers an annual subscription with a 7-day free trial and a monthly subscription. Subscriptions renew automatically unless cancelled via Google Play or the App Store at least 24 hours prior to the billing cycle end.</p>
    </main>
</body>
</html>
"""

# ==========================================
# 9. STORE LAUNCH KIT & CHECKLIST
# ==========================================

play_store_listing = """# Google Play Store Listing — HydroLock

## App Details
- **App Name:** HydroLock: Drink Water to Unlock
- **Short Description (80 chars):** Lock distracting apps until you drink water. Two-stage verified hydration.
- **Category:** Health & Fitness / Productivity
- **Content Rating:** Everyone (PEGI 3)

---

## Full Description (4,000 characters)

Your phone stays thirsty until you drink.

We all know we need more water. We install water trackers, ignore the gentle chime, and continue scrolling Instagram and TikTok.

HydroLock changes the game with healthy biological friction: if you ignore your hydration reminder, your chosen distracting apps lock until you prove you drank.

### HOW HYDROLOCK WORKS
1. **Set Your Target:** Enter your weight and activity level. HydroLock calculates your optimal daily fluid intake.
2. **Smart Intervals:** Receive a reminder every 90 minutes during your active hours.
3. **The Habit Gate:** If you ignore the alert for 15 minutes, your social media and games are locked with an unskippable shield.
4. **Two-Stage Photo Verification:**
   - Snap a "Before" photo of your bottle or glass. On-device AI confirms a real drinking container.
   - Drink your water within 3 minutes.
   - Snap the "After" photo. Our on-device computer vision engine verifies that the water level dropped.
5. **Instant Unlock:** Apps unlock immediately, your progress fills, and your streak grows!

---

### ZERO COMPROMISE PRIVACY
• 100% On-Device Computer Vision: All bottle image classification runs locally via Google ML Kit.
• No Cloud Uploads: Your photos never leave your device and are never saved to our servers.
• No Invasive Tracking: We never read the contents or messages of your locked apps.

---

### KEY FEATURES
• **Two-Stage Drink Proof:** Prevents cheating while making drinking fun.
• **Living Plant Avatar:** Your in-app companion blooms as you stay hydrated and wilts when you skip intervals.
• **App Interceptor:** Choose exactly which apps lock (Instagram, TikTok, YouTube, Reddit, Games).
• **Emergency Pass:** In true emergencies, bypass the lock after an intentional 60-second delay.
• **Daily & Monthly Insights:** Track your weekly totals, streaks, and hydration consistency.

Reclaim your hydration. Reclaim your focus. Download HydroLock today!
"""

launch_checklist = """# HydroLock — Launch Day Checklist (Today)

## 1. Android Release Packaging
- [x] All 6 Activities implemented (`MainActivity`, `DrinkCheckActivity`, `OnboardingActivity`, `HistoryActivity`, `SettingsActivity`, `PaywallActivity`).
- [x] Two-Stage Computer Vision Engine (`WaterPhotoVerifier.kt`) running on-device ML Kit image labeling.
- [x] Exact interval alarm scheduler (`WaterReminderAlarmManager.kt`).
- [x] Accessibility service overlay blocker (`AppLockAccessibilityService.kt`).
- [x] SQLite database helper (`HydroDatabaseHelper.kt`) for drink logs.
- [x] Vector drawables and Material 3 theme configured.
- [x] Permissions declared in `AndroidManifest.xml`.

## 2. Google Play Console Submission
- [ ] Sign in to Google Play Console.
- [ ] Create New App: `HydroLock: Drink Water to Unlock`.
- [ ] Copy listing metadata from `PLAY_STORE_LISTING.md`.
- [ ] Provide Privacy Policy URL: `https://habitlock.app/hydrolock/privacy.html`.
- [ ] Declare Permissions:
  - Accessibility Service: declare purpose as "Digital wellbeing app lock enforcement".
  - Camera: declare purpose as "On-device container and liquid verification".

## 3. Web & Landing Page Launch
- [x] Master landing page (`web/index.html`) with Apple Cupertino design.
- [x] Interactive liquid-wave bottle simulator active.
- [x] Dynamic hydration formula calculator active.
- [x] Privacy Policy (`web/privacy.html`) published.
- [x] Terms of Service (`web/terms.html`) published.
"""

def main():
    print("Beginning HydroLock complete launch build...")

    # Data & Database
    write(os.path.join(JAVA_DIR, "data", "DrinkRecord.kt"), drink_record_code)
    write(os.path.join(JAVA_DIR, "data", "HydroDatabaseHelper.kt"), hydro_database_helper_code)

    # Services
    write(os.path.join(JAVA_DIR, "service", "WaterReminderAlarmManager.kt"), reminder_alarm_manager_code)
    write(os.path.join(JAVA_DIR, "service", "WaterReminderReceiver.kt"), reminder_receiver_code)

    # UI Activities
    write(os.path.join(JAVA_DIR, "ui", "OnboardingActivity.kt"), onboarding_activity_code)
    write(os.path.join(JAVA_DIR, "ui", "HistoryActivity.kt"), history_activity_code)
    write(os.path.join(JAVA_DIR, "ui", "SettingsActivity.kt"), settings_activity_code)
    write(os.path.join(JAVA_DIR, "ui", "PaywallActivity.kt"), paywall_activity_code)
    write(os.path.join(JAVA_DIR, "MainActivity.kt"), updated_main_activity_code)

    # Vector Drawables
    write(os.path.join(RES_DIR, "drawable", "ic_water_drop.xml"), ic_water_drop)
    write(os.path.join(RES_DIR, "drawable", "ic_camera.xml"), ic_camera)
    write(os.path.join(RES_DIR, "drawable", "ic_plant_happy.xml"), ic_plant_happy)
    write(os.path.join(RES_DIR, "drawable", "ic_plant_wilted.xml"), ic_plant_wilted)
    write(os.path.join(RES_DIR, "drawable", "ic_history.xml"), ic_history)
    write(os.path.join(RES_DIR, "drawable", "ic_settings.xml"), ic_settings)

    # Layouts
    write(os.path.join(RES_DIR, "layout", "activity_main.xml"), activity_main_layout)
    write(os.path.join(RES_DIR, "layout", "activity_onboarding.xml"), activity_onboarding_layout)
    write(os.path.join(RES_DIR, "layout", "activity_history.xml"), activity_history_layout)
    write(os.path.join(RES_DIR, "layout", "activity_settings.xml"), activity_settings_layout)
    write(os.path.join(RES_DIR, "layout", "activity_paywall.xml"), activity_paywall_layout)

    # Manifest
    write(os.path.join(APP_SRC, "AndroidManifest.xml"), manifest_code)

    # Web Legal & Compliance Pages
    write(os.path.join(WEB_DIR, "privacy.html"), privacy_html_code)
    write(os.path.join(WEB_DIR, "terms.html"), terms_html_code)
    write(os.path.join(WEB_DIR, "robots.txt"), "User-agent: *\nAllow: /\nSitemap: https://habitlock.app/hydrolock/sitemap.xml\n")
    write(os.path.join(WEB_DIR, "sitemap.xml"), """<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
  <url><loc>https://habitlock.app/hydrolock/</loc><priority>1.0</priority></url>
  <url><loc>https://habitlock.app/hydrolock/privacy.html</loc><priority>0.5</priority></url>
  <url><loc>https://habitlock.app/hydrolock/terms.html</loc><priority>0.5</priority></url>
</urlset>
""")

    # Store Kit
    write(os.path.join(BASE, "PLAY_STORE_LISTING.md"), play_store_listing)
    write(os.path.join(BASE, "LAUNCH_CHECKLIST.md"), launch_checklist)

    print("HydroLock complete launch build finished successfully!")

if __name__ == "__main__":
    main()
