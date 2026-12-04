package com.habitlock.unlock.ui

import android.Manifest
import android.content.Intent
import android.content.pm.PackageManager
import android.os.Build
import android.os.Bundle
import android.widget.Button
import android.widget.ImageButton
import android.widget.ProgressBar
import android.widget.TextView
import android.widget.Toast
import androidx.appcompat.app.AppCompatActivity
import androidx.core.app.ActivityCompat
import androidx.core.content.ContextCompat
import com.habitlock.unlock.R
import com.habitlock.unlock.engine.PedometerSensorEngine

class PedometerActivity : AppCompatActivity(), PedometerSensorEngine.StepListener {

    private lateinit var pedometer: PedometerSensorEngine
    private lateinit var tvSteps: TextView
    private lateinit var tvSub: TextView
    private lateinit var pbSteps: ProgressBar
    private val targetSteps = 500

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_pedometer)

        findViewById<ImageButton>(R.id.btnBackPedometer)?.setOnClickListener { finish() }
        tvSteps = findViewById(R.id.tvStepsCount)
        tvSub = findViewById(R.id.tvStepsRemaining)
        pbSteps = findViewById(R.id.pbSteps)

        pbSteps.max = targetSteps
        tvSteps.text = "0"
        tvSub.text = "500 steps to earn 10 minutes"

        pedometer = PedometerSensorEngine(this)

        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.Q) {
            if (ContextCompat.checkSelfPermission(this, Manifest.permission.ACTIVITY_RECOGNITION) != PackageManager.PERMISSION_GRANTED) {
                ActivityCompat.requestPermissions(this, arrayOf(Manifest.permission.ACTIVITY_RECOGNITION), 201)
                return
            }
        }
        startCounting()
    }

    private fun startCounting() {
        pedometer.startListening(targetSteps, this)
    }

    override fun onStepUpdate(currentSteps: Int, targetSteps: Int) {
        runOnUiThread {
            tvSteps.text = currentSteps.toString()
            pbSteps.progress = currentSteps
            val remaining = (targetSteps - currentSteps).coerceAtLeast(0)
            tvSub.text = "$remaining steps remaining"
        }
    }

    override fun onGoalReached(rewardMinutes: Int) {
        runOnUiThread {
            val intent = Intent(this, MissionSuccessActivity::class.java).apply {
                putExtra("MISSION_TITLE", "500 Steps")
                putExtra("REWARD_MINUTES", 10)
                putExtra("REPS_OR_STEPS", 500)
            }
            startActivity(intent)
            finish()
        }
    }

    override fun onDestroy() {
        super.onDestroy()
        pedometer.stopListening()
    }
}
