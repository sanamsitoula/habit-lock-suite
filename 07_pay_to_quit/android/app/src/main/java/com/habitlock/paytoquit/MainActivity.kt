package com.habitlock.paytoquit
import android.os.Bundle
import android.widget.Button
import android.widget.TextView
import android.widget.Toast
import androidx.appcompat.app.AppCompatActivity
class MainActivity : AppCompatActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_main)
        findViewById<TextView>(R.id.tvStake)?.text = "Weekly Self-Pledge: 4 Gym Check-Ins (Local Only)"
        findViewById<Button>(R.id.btnCheckInGym)?.setOnClickListener {
            Toast.makeText(this, "On-Device Gym Check-In Logged: 1/4 visits completed!", Toast.LENGTH_LONG).show()
        }
    }
}
