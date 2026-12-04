package com.habitlock.unlock.ui

import android.content.Intent
import android.net.Uri
import android.os.Bundle
import android.provider.Settings
import android.view.View
import android.widget.Button
import android.widget.CheckBox
import android.widget.SeekBar
import android.widget.TextView
import android.widget.Toast
import androidx.appcompat.app.AlertDialog
import androidx.appcompat.app.AppCompatActivity
import com.habitlock.unlock.MainActivity
import com.habitlock.unlock.R
import com.habitlock.unlock.data.AppPreferences
import com.habitlock.unlock.data.UnlockDatabaseHelper

class OnboardingActivity : AppCompatActivity() {

    private var currentStep = 1
    private lateinit var prefs: AppPreferences
    private lateinit var dbHelper: UnlockDatabaseHelper

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_onboarding)

        prefs = AppPreferences(this)
        dbHelper = UnlockDatabaseHelper(this)

        updateStepView()
        setupListeners()
    }

    private fun setupListeners() {
        val btnNext = findViewById<Button>(R.id.btnOnboardingNext)
        val sbGoal = findViewById<SeekBar>(R.id.sbGoalMinutes)
        val tvGoalVal = findViewById<TextView>(R.id.tvGoalValue)

        sbGoal?.setOnSeekBarChangeListener(object : SeekBar.OnSeekBarChangeListener {
            override fun onProgressChanged(sb: SeekBar?, progress: Int, fromUser: Boolean) {
                val mins = (progress * 15).coerceAtLeast(15)
                tvGoalVal?.text = "$mins minutes / day"
                prefs.dailyGoalMinutes = mins
            }
            override fun onStartTrackingTouch(sb: SeekBar?) {}
            override fun onStopTrackingTouch(sb: SeekBar?) {}
        })

        btnNext?.setOnClickListener {
            if (currentStep < 4) {
                currentStep++
                updateStepView()
            } else {
                prefs.isOnboardingDone = true
                startActivity(Intent(this, MainActivity::class.java))
                finish()
            }
        }

        findViewById<Button>(R.id.btnGrantOverlay)?.setOnClickListener {
            if (!Settings.canDrawOverlays(this)) {
                AlertDialog.Builder(this)
                    .setTitle("Display Over Other Apps Disclosure")
                    .setMessage(
                        "Unlock uses \"Display over other apps\" solely on-device to show the Time Wallet lock screen when you open a locked app with 0 earned minutes.\n\nNo personal content or screen data is recorded or shared."
                    )
                    .setPositiveButton("I Understand & Agree") { _, _ ->
                        startActivity(
                            Intent(
                                Settings.ACTION_MANAGE_OVERLAY_PERMISSION,
                                Uri.parse("package:$packageName")
                            )
                        )
                    }
                    .setNegativeButton("Cancel", null)
                    .show()
            } else {
                Toast.makeText(this, "Overlay permission already enabled.", Toast.LENGTH_SHORT).show()
            }
        }

        findViewById<Button>(R.id.btnGrantAccessibility)?.setOnClickListener {
            AlertDialog.Builder(this)
                .setTitle("AccessibilityService API Disclosure")
                .setMessage(
                    "Unlock uses Android's AccessibilityService API solely on-device to detect the foreground package name of distracting apps you choose to lock (such as social media or games) and display your Time Wallet shield.\n\nUnlock never reads messages, passwords, typed text, or personal screen contents, and never collects or transmits Accessibility data."
                )
                .setPositiveButton("I Understand & Agree") { _, _ ->
                    startActivity(Intent(Settings.ACTION_ACCESSIBILITY_SETTINGS))
                }
                .setNegativeButton("Cancel", null)
                .show()
        }
    }

    private fun updateStepView() {
        val step1 = findViewById<View>(R.id.layoutStep1)
        val step2 = findViewById<View>(R.id.layoutStep2)
        val step3 = findViewById<View>(R.id.layoutStep3)
        val step4 = findViewById<View>(R.id.layoutStep4)
        val btnNext = findViewById<Button>(R.id.btnOnboardingNext)

        step1.visibility = if (currentStep == 1) View.VISIBLE else View.GONE
        step2.visibility = if (currentStep == 2) View.VISIBLE else View.GONE
        step3.visibility = if (currentStep == 3) View.VISIBLE else View.GONE
        step4.visibility = if (currentStep == 4) View.VISIBLE else View.GONE

        btnNext.text = if (currentStep == 4) "Enter Unlock →" else "Continue →"
    }
}
