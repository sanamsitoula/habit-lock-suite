package com.habitlock.unlock.ui

import android.os.Bundle
import android.widget.Button
import android.widget.ImageButton
import android.widget.Toast
import androidx.appcompat.app.AppCompatActivity
import com.habitlock.unlock.R
import com.habitlock.unlock.data.AppPreferences

class PaywallActivity : AppCompatActivity() {

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_paywall)

        val prefs = AppPreferences(this)
        findViewById<ImageButton>(R.id.btnClosePaywall)?.setOnClickListener { finish() }

        findViewById<Button>(R.id.btnSubscribeAnnual)?.setOnClickListener {
            prefs.isProUser = true
            Toast.makeText(this, "Early Access Pro unlocked free — no payment required!", Toast.LENGTH_LONG).show()
            finish()
        }

        findViewById<Button>(R.id.btnSubscribeMonthly)?.setOnClickListener {
            finish()
        }
    }
}
