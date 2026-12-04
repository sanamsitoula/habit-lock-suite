package com.habitlock.buddyalarm.service

import android.os.Bundle
import android.widget.Button
import android.widget.TextView
import android.widget.Toast
import androidx.appcompat.app.AppCompatActivity
import com.habitlock.buddyalarm.R
import com.habitlock.buddyalarm.data.AppPreferences
import com.habitlock.buddyalarm.engine.SquadAlarmDetector

class LockShieldActivity : AppCompatActivity() {

    private lateinit var prefs: AppPreferences
    private lateinit var engine: SquadAlarmDetector

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_lock_shield)

        prefs = AppPreferences(this)
        engine = SquadAlarmDetector(this)

        val targetApp = intent.getStringExtra("EXTRA_LOCKED_PACKAGE") ?: "Distracting App"

        findViewById<TextView>(R.id.tvShieldApp)?.text = targetApp
        findViewById<TextView>(R.id.tvShieldTagline)?.text = "Don't let your friend down."

        findViewById<Button>(R.id.btnDoMission)?.text = "Take Eyes-Open Selfie"
        findViewById<Button>(R.id.btnDoMission)?.setOnClickListener {
            engine.executeVerification(object : SquadAlarmDetector.VerificationCallback {
                override fun onSuccess(rewardMinutes: Int) {
                    prefs.addMinutes(rewardMinutes)
                    Toast.makeText(this@LockShieldActivity, "Unlocked! Earned $rewardMinutes minutes.", Toast.LENGTH_SHORT).show()
                    finish()
                }

                override fun onFailure(reason: String) {
                    Toast.makeText(this@LockShieldActivity, "Verification failed: $reason", Toast.LENGTH_SHORT).show()
                }
            })
        }

        findViewById<Button>(R.id.btnEmergencyUnlock)?.setOnClickListener {
            prefs.resetStreak()
            prefs.addMinutes(10)
            Toast.makeText(this, "Emergency pass granted (+10 min). Streak reset.", Toast.LENGTH_LONG).show()
            finish()
        }
    }

    @Deprecated("Deprecated in Java")
    override fun onBackPressed() {
        // Lock screen cannot be dismissed via back button
        moveTaskToBack(true)
    }
}
