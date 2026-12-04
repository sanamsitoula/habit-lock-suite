package com.habitlock.unlock.ui

import android.animation.ValueAnimator
import android.content.Context
import android.content.Intent
import android.os.Build
import android.os.Bundle
import android.os.CountDownTimer
import android.os.VibrationEffect
import android.os.Vibrator
import android.view.View
import android.view.animation.AccelerateDecelerateInterpolator
import android.widget.Button
import android.widget.ImageButton
import android.widget.TextView
import androidx.appcompat.app.AppCompatActivity
import com.habitlock.unlock.R

class BreathingActivity : AppCompatActivity() {

    private lateinit var tvPhase: TextView
    private lateinit var tvTimer: TextView
    private lateinit var circleView: View
    private var countDownTimer: CountDownTimer? = null
    private var totalSeconds = 120 // 2 minutes

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_breathing)

        findViewById<ImageButton>(R.id.btnBackBreathe)?.setOnClickListener { finish() }
        tvPhase = findViewById(R.id.tvBreathePhase)
        tvTimer = findViewById(R.id.tvBreatheTimer)
        circleView = findViewById(R.id.viewBreathingCircle)

        startBreathingCycle()
    }

    private fun startBreathingCycle() {
        // 4-7-8 Breathing Cycle (19s per cycle)
        countDownTimer = object : CountDownTimer((totalSeconds * 1000).toLong(), 1000) {
            override fun onTick(millisUntilFinished: Long) {
                val secRemaining = millisUntilFinished / 1000
                val min = secRemaining / 60
                val sec = secRemaining % 60
                tvTimer.text = String.format("%02d:%02d", min, sec)

                val cyclePos = (120 - secRemaining) % 19
                when (cyclePos) {
                    0L -> animateBreath(true, "Inhale deeply (4s)")
                    4L -> tvPhase.text = "Hold breath gently (7s)"
                    11L -> animateBreath(false, "Exhale slowly (8s)")
                }
            }

            override fun onFinish() {
                val intent = Intent(this@BreathingActivity, MissionSuccessActivity::class.java).apply {
                    putExtra("MISSION_TITLE", "Guided Breathing")
                    putExtra("REWARD_MINUTES", 5)
                    putExtra("REPS_OR_STEPS", 2)
                }
                startActivity(intent)
                finish()
            }
        }.start()
    }

    private fun animateBreath(expand: Boolean, label: String) {
        tvPhase.text = label
        triggerHaptic()
        val startScale = if (expand) 0.6f else 1.2f
        val endScale = if (expand) 1.2f else 0.6f

        ValueAnimator.ofFloat(startScale, endScale).apply {
            duration = if (expand) 4000 else 8000
            interpolator = AccelerateDecelerateInterpolator()
            addUpdateListener {
                val s = it.animatedValue as Float
                circleView.scaleX = s
                circleView.scaleY = s
            }
            start()
        }
    }

    private fun triggerHaptic() {
        val vibrator = getSystemService(Context.VIBRATOR_SERVICE) as Vibrator
        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.O) {
            vibrator.vibrate(VibrationEffect.createOneShot(50, VibrationEffect.DEFAULT_AMPLITUDE))
        }
    }

    override fun onDestroy() {
        super.onDestroy()
        countDownTimer?.cancel()
    }
}
