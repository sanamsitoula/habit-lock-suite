package com.habitlock.versegate

import android.content.Intent
import android.os.Bundle
import android.widget.Button
import android.widget.TextView
import androidx.appcompat.app.AppCompatActivity
import com.habitlock.versegate.data.VerseDatabaseHelper
import com.habitlock.versegate.data.VersePreferences
import com.habitlock.versegate.ui.PlansActivity
import com.habitlock.versegate.ui.PrayerJournalActivity
import com.habitlock.versegate.ui.ReciteActivity

class MainActivity : AppCompatActivity() {
    private lateinit var db: VerseDatabaseHelper
    private lateinit var prefs: VersePreferences

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_main)

        db = VerseDatabaseHelper(this)
        prefs = VersePreferences(this)

        updateUi()

        findViewById<Button>(R.id.btnReciteToday)?.setOnClickListener {
            startActivity(Intent(this, ReciteActivity::class.java))
        }

        findViewById<Button>(R.id.btnPlans)?.setOnClickListener {
            startActivity(Intent(this, PlansActivity::class.java))
        }

        findViewById<Button>(R.id.btnJournal)?.setOnClickListener {
            startActivity(Intent(this, PrayerJournalActivity::class.java))
        }
    }

    override fun onResume() {
        super.onResume()
        updateUi()
    }

    private fun updateUi() {
        val verse = db.getTodayVerse()
        findViewById<TextView>(R.id.tvReference)?.text = verse.reference
        findViewById<TextView>(R.id.tvVerseText)?.text = "\"${verse.text}\""
        findViewById<TextView>(R.id.tvReflection)?.text = verse.reflection
        findViewById<TextView>(R.id.tvStreak)?.text = "${prefs.streakDays} Day Devotion Streak 🌿"

        val statusText = if (prefs.isGateOpenToday) "Gate Open: Apps Unlocked ☀️" else "Gate Closed: Recite to Unlock 🔒"
        findViewById<TextView>(R.id.tvGateStatus)?.text = statusText
    }
}
