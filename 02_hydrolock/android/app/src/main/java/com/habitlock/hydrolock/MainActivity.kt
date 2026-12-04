package com.habitlock.hydrolock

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
