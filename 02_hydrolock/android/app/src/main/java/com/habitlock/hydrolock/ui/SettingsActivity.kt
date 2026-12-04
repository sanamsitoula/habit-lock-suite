package com.habitlock.hydrolock.ui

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
