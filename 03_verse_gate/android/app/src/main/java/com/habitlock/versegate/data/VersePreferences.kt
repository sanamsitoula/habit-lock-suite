package com.habitlock.versegate.data

import android.content.Context
import android.content.SharedPreferences
import java.text.SimpleDateFormat
import java.util.Date
import java.util.Locale

class VersePreferences(context: Context) {
    private val prefs: SharedPreferences = context.getSharedPreferences("verse_gate_prefs", Context.MODE_PRIVATE)

    var streakDays: Int
        get() = prefs.getInt("key_streak", 7)
        set(v) = prefs.edit().putInt("key_streak", v).apply()

    var isGateOpenToday: Boolean
        get() {
            val today = SimpleDateFormat("yyyyMMdd", Locale.getDefault()).format(Date())
            return prefs.getString("key_last_recited_date", "") == today
        }
        set(value) {
            if (value) {
                val today = SimpleDateFormat("yyyyMMdd", Locale.getDefault()).format(Date())
                prefs.edit().putString("key_last_recited_date", today).apply()
                streakDays++
            }
        }
}
