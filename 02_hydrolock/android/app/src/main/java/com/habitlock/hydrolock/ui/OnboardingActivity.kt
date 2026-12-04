package com.habitlock.hydrolock.ui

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
