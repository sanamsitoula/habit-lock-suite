package com.habitlock.unlock

import android.content.Intent
import android.net.Uri
import android.os.Bundle
import android.provider.Settings
import android.widget.Button
import android.widget.ImageButton
import android.widget.ProgressBar
import android.widget.TextView
import android.widget.Toast
import androidx.appcompat.app.AppCompatActivity
import com.habitlock.unlock.data.AppPreferences
import com.habitlock.unlock.data.UnlockDatabaseHelper
import com.habitlock.unlock.service.LockOverlayService
import com.habitlock.unlock.service.LockShieldActivity
import com.habitlock.unlock.ui.CameraPoseActivity
import com.habitlock.unlock.ui.MissionPickerActivity
import com.habitlock.unlock.ui.OnboardingActivity
import com.habitlock.unlock.ui.PaywallActivity
import com.habitlock.unlock.ui.StatsActivity
import com.habitlock.unlock.ui.SettingsActivity

class MainActivity : AppCompatActivity() {

    private lateinit var prefs: AppPreferences
    private lateinit var dbHelper: UnlockDatabaseHelper

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)

        prefs = AppPreferences(this)
        dbHelper = UnlockDatabaseHelper(this)

        if (!prefs.isOnboardingDone) {
            startActivity(Intent(this, OnboardingActivity::class.java))
            finish()
            return
        }

        setContentView(R.layout.activity_main)

        setupButtons()
        startMonitoringService()
    }

    override fun onResume() {
        super.onResume()
        updateDashboard()
    }

    private fun setupButtons() {
        findViewById<Button>(R.id.btnEarnTimeNow)?.setOnClickListener {
            startActivity(Intent(this, MissionPickerActivity::class.java))
        }

        findViewById<Button>(R.id.btnQuickSquat)?.setOnClickListener {
            val intent = Intent(this, CameraPoseActivity::class.java).apply {
                putExtra("IS_SQUAT", true)
                putExtra("TARGET_REPS", 20)
            }
            startActivity(intent)
        }

        findViewById<Button>(R.id.btnQuickWalk)?.setOnClickListener {
            val intent = Intent(this, MissionPickerActivity::class.java)
            startActivity(intent)
        }

        findViewById<ImageButton>(R.id.btnStats)?.setOnClickListener {
            startActivity(Intent(this, StatsActivity::class.java))
        }

        findViewById<ImageButton>(R.id.btnSettings)?.setOnClickListener {
            startActivity(Intent(this, SettingsActivity::class.java))
        }

        findViewById<Button>(R.id.btnProBanner)?.setOnClickListener {
            startActivity(Intent(this, PaywallActivity::class.java))
        }

        findViewById<Button>(R.id.btnTestShield)?.setOnClickListener {
            startActivity(Intent(this, LockShieldActivity::class.java))
        }
    }

    private fun updateDashboard() {
        val wallet = prefs.walletMinutes
        findViewById<TextView>(R.id.tvWalletMinutes)?.text = wallet.toString()
        findViewById<TextView>(R.id.tvStreakCount)?.text = "${prefs.streakDays}d"

        val todayMissions = dbHelper.getTodayMissionsCount()
        // missions count: $todayMissions

        val earnedToday = dbHelper.getTodayMinutesEarned()
        findViewById<TextView>(R.id.tvEarnedToday)?.text = "+$earnedToday min"

        val goal = prefs.dailyGoalMinutes
        findViewById<TextView>(R.id.tvGoalTarget)?.text = "$goal min/day"

        val progress = if (goal > 0) ((wallet.toFloat() / goal) * 100).toInt().coerceIn(0, 100) else 50
        findViewById<ProgressBar>(R.id.pbWalletProgress)?.progress = progress
    }

    private fun startMonitoringService() {
        try {
            val serviceIntent = Intent(this, LockOverlayService::class.java)
            if (android.os.Build.VERSION.SDK_INT >= android.os.Build.VERSION_CODES.O) {
                startForegroundService(serviceIntent)
            } else {
                startService(serviceIntent)
            }
        } catch (e: Exception) {
            e.printStackTrace()
        }
    }
}
