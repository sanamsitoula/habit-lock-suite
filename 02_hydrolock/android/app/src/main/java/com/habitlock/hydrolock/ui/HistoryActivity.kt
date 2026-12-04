package com.habitlock.hydrolock.ui

import android.os.Bundle
import android.widget.Button
import android.widget.TextView
import androidx.appcompat.app.AppCompatActivity
import com.habitlock.hydrolock.R
import com.habitlock.hydrolock.data.HydroDatabaseHelper
import com.habitlock.hydrolock.data.HydroPreferences
import java.text.SimpleDateFormat
import java.util.Date
import java.util.Locale

class HistoryActivity : AppCompatActivity() {

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_history)

        val prefs = HydroPreferences(this)
        val dbHelper = HydroDatabaseHelper(this)

        val tvTotalToday = findViewById<TextView>(R.id.tvHistoryTodayTotal)
        val tvStreak = findViewById<TextView>(R.id.tvHistoryStreak)
        val tvRecentList = findViewById<TextView>(R.id.tvRecentDrinksList)

        tvTotalToday.text = String.format("%d ml", prefs.todayLoggedMl)
        tvStreak.text = String.format("%d Days", prefs.streakDays)

        val drinks = dbHelper.getRecentDrinks(10)
        if (drinks.isEmpty()) {
            tvRecentList.text = "No drinks logged yet today.\nTap 'Verify Drink with Camera' on the home screen to log your first verified drink!"
        } else {
            val sdf = SimpleDateFormat("hh:mm a", Locale.US)
            val sb = StringBuilder()
            for (d in drinks) {
                val timeStr = sdf.format(Date(d.timestamp))
                val status = if (d.isVerifiedByPhoto) "✓ Verified Bottle" else "Manual"
                sb.append("• ").append(timeStr).append(" — ").append(d.amountMl).append(" ml (").append(status).append(")\n")
            }
            tvRecentList.text = sb.toString()
        }

        findViewById<Button>(R.id.btnBackHistory)?.setOnClickListener { finish() }
    }
}
