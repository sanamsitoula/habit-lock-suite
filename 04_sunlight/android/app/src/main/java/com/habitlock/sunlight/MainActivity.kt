package com.habitlock.sunlight

import android.content.Intent
import android.os.Bundle
import android.os.CountDownTimer
import android.widget.Button
import android.widget.TextView
import android.widget.Toast
import androidx.appcompat.app.AppCompatActivity
import com.habitlock.sunlight.data.SunlightPreferences

class MainActivity : AppCompatActivity() {
    private lateinit var prefs: SunlightPreferences
    private var timer: CountDownTimer? = null

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_main)
        prefs = SunlightPreferences(this)

        updateUi()

        findViewById<Button>(R.id.btnStartOutdoorTimer)?.setOnClickListener {
            startOutdoorCountdown()
        }
    }

    private fun updateUi() {
        findViewById<TextView>(R.id.tvStreak)?.text = "${prefs.streakDays} Sunlit Mornings ☀️"
        val status = if (prefs.isSunSessionDoneToday) "Morning Sunlight Done! Apps Unlocked ☀️" else "Morning Lock Active. Get 10 min sun! 🔒"
        findViewById<TextView>(R.id.tvStatus)?.text = status
    }

    private fun startOutdoorCountdown() {
        findViewById<Button>(R.id.btnStartOutdoorTimer)?.isEnabled = false
        val tvTimer = findViewById<TextView>(R.id.tvOutdoorTimer)

        timer = object : CountDownTimer(600000, 1000) {
            override fun onTick(ms: Long) {
                val sec = ms / 1000
                tvTimer.text = String.format("%02d:%02d", sec / 60, sec % 60)
            }
            override fun onFinish() {
                prefs.isSunSessionDoneToday = true
                updateUi()
                Toast.makeText(this@MainActivity, "10 min outdoor morning light complete! Apps unlocked.", Toast.LENGTH_LONG).show()
            }
        }.start()
    }

    override fun onDestroy() {
        super.onDestroy()
        timer?.cancel()
    }
}
