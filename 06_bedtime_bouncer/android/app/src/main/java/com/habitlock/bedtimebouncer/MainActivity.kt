package com.habitlock.bedtimebouncer
import android.os.Bundle
import android.widget.Button
import android.widget.TextView
import android.widget.Toast
import androidx.appcompat.app.AppCompatActivity
import com.habitlock.bedtimebouncer.data.BouncerPreferences
class MainActivity : AppCompatActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_main)
        val prefs = BouncerPreferences(this)
        findViewById<TextView>(R.id.tvStreak)?.text = "${prefs.onTimeStreak} Nights on Time 🌙"
        findViewById<Button>(R.id.btnWinddown)?.setOnClickListener {
            Toast.makeText(this, "Wind-down routine complete! Sleep well.", Toast.LENGTH_SHORT).show()
        }
    }
}
