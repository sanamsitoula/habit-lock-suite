package com.habitlock.hydrolock.ui

import android.os.Bundle
import android.widget.Button
import android.widget.Toast
import androidx.appcompat.app.AppCompatActivity
import com.habitlock.hydrolock.R

class PaywallActivity : AppCompatActivity() {

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_paywall)

        findViewById<Button>(R.id.btnSubscribeAnnual)?.setOnClickListener {
            Toast.makeText(this, "Early Access Pro unlocked free — no charge!", Toast.LENGTH_LONG).show()
            finish()
        }

        findViewById<Button>(R.id.btnSubscribeMonthly)?.setOnClickListener {
            finish()
        }

        findViewById<Button>(R.id.btnClosePaywall)?.setOnClickListener {
            finish()
        }
    }
}
