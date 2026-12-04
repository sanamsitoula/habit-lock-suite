package com.habitlock.versegate.service

import android.content.Intent
import android.os.Bundle
import android.widget.Button
import android.widget.TextView
import androidx.appcompat.app.AppCompatActivity
import com.habitlock.versegate.R
import com.habitlock.versegate.ui.ReciteActivity

class LockShieldActivity : AppCompatActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_lock_shield)

        findViewById<Button>(R.id.btnOpenGate)?.setOnClickListener {
            startActivity(Intent(this, ReciteActivity::class.java))
            finish()
        }
    }

    override fun onBackPressed() {
        val homeIntent = Intent(Intent.ACTION_MAIN).apply {
            addCategory(Intent.CATEGORY_HOME)
            flags = Intent.FLAG_ACTIVITY_NEW_TASK
        }
        startActivity(homeIntent)
        finish()
    }
}
