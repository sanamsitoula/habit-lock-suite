package com.habitlock.unlock.ui

import android.os.Bundle
import android.widget.ImageButton
import android.widget.Switch
import android.widget.TextView
import android.widget.Toast
import androidx.appcompat.app.AppCompatActivity
import com.habitlock.unlock.R
import com.habitlock.unlock.data.AppPreferences
import com.habitlock.unlock.data.UnlockDatabaseHelper

class SettingsActivity : AppCompatActivity() {

    private lateinit var prefs: AppPreferences
    private lateinit var db: UnlockDatabaseHelper

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_settings)

        prefs = AppPreferences(this)
        db = UnlockDatabaseHelper(this)

        findViewById<ImageButton>(R.id.btnBackSettings)?.setOnClickListener { finish() }

        val swSchedule = findViewById<Switch>(R.id.swScheduleLock)
        swSchedule?.isChecked = prefs.isScheduleEnabled
        swSchedule?.setOnCheckedChangeListener { _, isChecked ->
            prefs.isScheduleEnabled = isChecked
            Toast.makeText(this, if (isChecked) "Lock active 9 AM - 11 PM" else "Lock active 24/7", Toast.LENGTH_SHORT).show()
        }
    }
}
