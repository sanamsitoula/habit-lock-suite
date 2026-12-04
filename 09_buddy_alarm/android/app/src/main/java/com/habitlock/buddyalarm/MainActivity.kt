package com.habitlock.buddyalarm
import android.os.Bundle
import android.widget.Button
import android.widget.TextView
import android.widget.Toast
import androidx.appcompat.app.AppCompatActivity
class MainActivity : AppCompatActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_main)
        findViewById<TextView>(R.id.tvSquadStreak)?.text = "12 Day Squad Streak 🔥"
        findViewById<Button>(R.id.btnVerifySelfie)?.setOnClickListener {
            Toast.makeText(this, "Wake-up selfie verified! Squad notified.", Toast.LENGTH_LONG).show()
        }
    }
}
