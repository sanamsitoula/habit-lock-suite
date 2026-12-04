package com.habitlock.hydrolock.service

import android.content.Intent
import android.os.Bundle
import android.widget.Button
import android.widget.TextView
import android.widget.Toast
import androidx.appcompat.app.AppCompatActivity
import com.habitlock.hydrolock.R
import com.habitlock.hydrolock.data.HydroPreferences
import com.habitlock.hydrolock.ui.DrinkCheckActivity

class LockShieldActivity : AppCompatActivity() {

    private lateinit var prefs: HydroPreferences

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_lock_shield)

        prefs = HydroPreferences(this)
        val targetApp = intent.getStringExtra("EXTRA_LOCKED_PACKAGE") ?: "Social App"

        findViewById<TextView>(R.id.tvShieldApp)?.text = targetApp
        findViewById<TextView>(R.id.tvShieldTagline)?.text = "Your phone stays thirsty until you drink."

        findViewById<Button>(R.id.btnDoMission)?.apply {
            text = "Drink 250ml & Verify Bottle"
            setOnClickListener {
                val intent = Intent(this@LockShieldActivity, DrinkCheckActivity::class.java)
                startActivity(intent)
                finish()
            }
        }

        findViewById<Button>(R.id.btnEmergencyUnlock)?.setOnClickListener {
            prefs.isThirstyOverdue = false
            prefs.streakDays = 0
            Toast.makeText(this, "Emergency pass granted. Streak reset to 0.", Toast.LENGTH_LONG).show()
            finish()
        }
    }

    @Deprecated("Deprecated in Java")
    override fun onBackPressed() {
        moveTaskToBack(true)
    }
}
