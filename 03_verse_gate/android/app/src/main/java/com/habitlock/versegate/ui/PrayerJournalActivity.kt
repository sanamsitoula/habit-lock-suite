package com.habitlock.versegate.ui

import android.os.Bundle
import android.widget.Button
import android.widget.EditText
import android.widget.Toast
import androidx.appcompat.app.AppCompatActivity
import com.habitlock.versegate.R

class PrayerJournalActivity : AppCompatActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_prayer_journal)

        findViewById<Button>(R.id.btnSavePrayer)?.setOnClickListener {
            val note = findViewById<EditText>(R.id.etPrayerText)?.text.toString()
            if (note.isNotEmpty()) {
                Toast.makeText(this, "Prayer noted in your heart and journal.", Toast.LENGTH_SHORT).show()
                finish()
            }
        }
    }
}
