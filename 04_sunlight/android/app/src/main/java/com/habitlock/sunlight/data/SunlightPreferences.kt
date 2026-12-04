package com.habitlock.sunlight.data

import android.content.Context
import java.text.SimpleDateFormat
import java.util.Date
import java.util.Locale

class SunlightPreferences(context: Context) {
    private val prefs = context.getSharedPreferences("sunlight_prefs", Context.MODE_PRIVATE)

    var streakDays: Int
        get() = prefs.getInt("key_streak", 5)
        set(v) = prefs.edit().putInt("key_streak", v).apply()

    var isSunSessionDoneToday: Boolean
        get() {
            val today = SimpleDateFormat("yyyyMMdd", Locale.getDefault()).format(Date())
            return prefs.getString("key_last_date", "") == today
        }
        set(v) {
            if (v) {
                val today = SimpleDateFormat("yyyyMMdd", Locale.getDefault()).format(Date())
                prefs.edit().putString("key_last_date", today).apply()
                streakDays++
            }
        }
}
