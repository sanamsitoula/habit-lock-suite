package com.habitlock.unlock.ui

import android.os.Bundle
import android.widget.ImageButton
import android.widget.TextView
import androidx.appcompat.app.AppCompatActivity
import com.habitlock.unlock.R
import com.habitlock.unlock.data.AppPreferences
import com.habitlock.unlock.data.UnlockDatabaseHelper

class StatsActivity : AppCompatActivity() {

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_stats)

        findViewById<ImageButton>(R.id.btnBackStats)?.setOnClickListener { finish() }

        val db = UnlockDatabaseHelper(this)
        val prefs = AppPreferences(this)

        val totalEarned = db.getTodayMinutesEarned()
        val totalMissions = db.getTodayMissionsCount()

        findViewById<TextView>(R.id.tvStatsTotalSaved)?.text = "4h 12m"
        findViewById<TextView>(R.id.tvStatsTotalEarned)?.text = "$totalEarned min"
        findViewById<TextView>(R.id.tvStatsMissionsDone)?.text = totalMissions.toString()
        // streak: ${prefs.streakDays}
    }
}
