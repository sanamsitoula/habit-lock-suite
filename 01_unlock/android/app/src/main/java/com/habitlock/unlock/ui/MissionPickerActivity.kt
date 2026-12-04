package com.habitlock.unlock.ui

import android.content.Intent
import android.os.Bundle
import android.widget.Button
import android.widget.ImageButton
import androidx.appcompat.app.AppCompatActivity
import com.habitlock.unlock.R

class MissionPickerActivity : AppCompatActivity() {

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_mission_picker)

        findViewById<ImageButton>(R.id.btnBack)?.setOnClickListener { finish() }

        // Squats (20 reps, 15 min reward)
        findViewById<Button>(R.id.btnStartSquats)?.setOnClickListener {
            val intent = Intent(this, CameraPoseActivity::class.java).apply {
                putExtra("IS_SQUAT", true)
                putExtra("TARGET_REPS", 20)
                putExtra("MISSION_TITLE", "20 Squats")
                putExtra("REWARD_MIN", 15)
            }
            startActivity(intent)
            finish()
        }

        // Push-ups (10 reps, 15 min reward)
        findViewById<Button>(R.id.btnStartPushups)?.setOnClickListener {
            val intent = Intent(this, CameraPoseActivity::class.java).apply {
                putExtra("IS_SQUAT", false)
                putExtra("TARGET_REPS", 10)
                putExtra("MISSION_TITLE", "10 Push-ups")
                putExtra("REWARD_MIN", 15)
            }
            startActivity(intent)
            finish()
        }

        // Walk (500 steps, 10 min reward)
        findViewById<Button>(R.id.btnStartWalk)?.setOnClickListener {
            startActivity(Intent(this, PedometerActivity::class.java))
            finish()
        }

        // Read (5 min, 10 min reward)
        findViewById<Button>(R.id.btnStartReading)?.setOnClickListener {
            startActivity(Intent(this, ReaderActivity::class.java))
            finish()
        }

        // Breathe (2 min, 5 min reward)
        findViewById<Button>(R.id.btnStartBreathe)?.setOnClickListener {
            startActivity(Intent(this, BreathingActivity::class.java))
            finish()
        }
    }
}
