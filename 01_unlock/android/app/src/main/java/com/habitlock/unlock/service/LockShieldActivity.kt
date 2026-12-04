package com.habitlock.unlock.service

import android.content.Intent
import android.os.Bundle
import android.os.CountDownTimer
import android.view.View
import android.widget.Button
import android.widget.EditText
import android.widget.LinearLayout
import android.widget.TextView
import android.widget.Toast
import androidx.appcompat.app.AppCompatActivity
import com.habitlock.unlock.R
import com.habitlock.unlock.data.AppPreferences
import com.habitlock.unlock.ui.MissionPickerActivity

class LockShieldActivity : AppCompatActivity() {

    private lateinit var prefs: AppPreferences
    private var isEmergencyCountingDown = false
    private var countDownTimer: CountDownTimer? = null

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_lock_shield)

        prefs = AppPreferences(this)

        val targetPkg = intent.getStringExtra("LOCKED_PACKAGE") ?: "Distracting App"
        findViewById<TextView>(R.id.tvLockedAppTitle)?.text = "App is Locked"
        findViewById<TextView>(R.id.tvLockedSubtitle)?.text = "Scroll after you've earned it."

        findViewById<Button>(R.id.btnEarnTimeNow)?.setOnClickListener {
            val missionIntent = Intent(this, MissionPickerActivity::class.java)
            startActivity(missionIntent)
            finish()
        }

        setupEmergencyUnlock()
    }

    private fun setupEmergencyUnlock() {
        val btnEmergency = findViewById<Button>(R.id.btnEmergencyUnlock)
        val layoutEmergency = findViewById<LinearLayout>(R.id.layoutEmergencyConfirm)
        val tvTimer = findViewById<TextView>(R.id.tvEmergencyTimer)
        val etPhrase = findViewById<EditText>(R.id.etEmergencyPhrase)
        val btnConfirm = findViewById<Button>(R.id.btnConfirmEmergencyUnlock)

        btnEmergency?.setOnClickListener {
            if (!prefs.canUseEmergencyUnlock()) {
                Toast.makeText(this, "Daily emergency unlock limit reached (max 2/day)", Toast.LENGTH_LONG).show()
                return@setOnClickListener
            }

            btnEmergency.visibility = View.GONE
            layoutEmergency?.visibility = View.VISIBLE

            countDownTimer = object : CountDownTimer(60000, 1000) {
                override fun onTick(millisUntilFinished: Long) {
                    val sec = millisUntilFinished / 1000
                    tvTimer?.text = "Wait $sec seconds before unlock..."
                }

                override fun onFinish() {
                    tvTimer?.text = "Type sentence below to confirm breaking streak"
                    etPhrase?.isEnabled = true
                    btnConfirm?.isEnabled = true
                }
            }.start()
        }

        btnConfirm?.setOnClickListener {
            val typed = etPhrase?.text.toString().trim()
            if (typed == "I choose to break my streak") {
                prefs.recordEmergencyUnlock()
                prefs.addMinutes(15) // Grant 15 min emergency grace
                Toast.makeText(this, "Emergency unlock activated. Streak reset to 0.", Toast.LENGTH_LONG).show()
                finish()
            } else {
                Toast.makeText(this, "Type exactly: I choose to break my streak", Toast.LENGTH_SHORT).show()
            }
        }
    }

    override fun onBackPressed() {
        // Prevent dismissal by back button - redirect to home launcher
        val homeIntent = Intent(Intent.ACTION_MAIN).apply {
            addCategory(Intent.CATEGORY_HOME)
            flags = Intent.FLAG_ACTIVITY_NEW_TASK
        }
        startActivity(homeIntent)
        finish()
    }

    override fun onDestroy() {
        super.onDestroy()
        countDownTimer?.cancel()
    }
}
