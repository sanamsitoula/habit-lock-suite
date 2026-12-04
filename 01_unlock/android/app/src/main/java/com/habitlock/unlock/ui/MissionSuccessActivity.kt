package com.habitlock.unlock.ui

import android.content.Intent
import android.os.Bundle
import android.widget.Button
import android.widget.TextView
import androidx.appcompat.app.AppCompatActivity
import com.habitlock.unlock.MainActivity
import com.habitlock.unlock.R
import com.habitlock.unlock.data.AppPreferences
import com.habitlock.unlock.data.UnlockDatabaseHelper

class MissionSuccessActivity : AppCompatActivity() {

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_mission_success)

        val missionTitle = intent.getStringExtra("MISSION_TITLE") ?: "Healthy Mission"
        val rewardMin = intent.getIntExtra("REWARD_MINUTES", 15)
        val repsOrSteps = intent.getIntExtra("REPS_OR_STEPS", 20)

        val prefs = AppPreferences(this)
        val dbHelper = UnlockDatabaseHelper(this)

        // Save progress to database
        dbHelper.recordCompletedMission(missionTitle, repsOrSteps, rewardMin)
        prefs.addMinutes(rewardMin)
        prefs.incrementStreak()

        findViewById<TextView>(R.id.tvRewardBadge)?.text = "+$rewardMin MIN"
        findViewById<TextView>(R.id.tvSuccessSubtitle)?.text = "Earned from $missionTitle"
        findViewById<TextView>(R.id.tvNewWalletBalance)?.text = "${prefs.walletMinutes} min in Time Wallet"
        findViewById<TextView>(R.id.tvUpdatedStreak)?.text = "${prefs.streakDays} Day Streak 🔥"

        findViewById<Button>(R.id.btnDoneSuccess)?.setOnClickListener {
            val intent = Intent(this, MainActivity::class.java).apply {
                flags = Intent.FLAG_ACTIVITY_CLEAR_TOP or Intent.FLAG_ACTIVITY_NEW_TASK
            }
            startActivity(intent)
            finish()
        }
    }
}
