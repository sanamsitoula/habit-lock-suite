package com.habitlock.bedtimebouncer.data
import android.content.Context
import java.util.Calendar
class BouncerPreferences(context: Context) {
    private val prefs = context.getSharedPreferences("bouncer_prefs", Context.MODE_PRIVATE)
    var bedtimeHour: Int get() = prefs.getInt("key_bedtime_h", 23); set(v) = prefs.edit().putInt("key_bedtime_h", v).apply()
    var wakeHour: Int get() = prefs.getInt("key_wake_h", 7); set(v) = prefs.edit().putInt("key_wake_h", v).apply()
    var onTimeStreak: Int get() = prefs.getInt("key_streak", 6); set(v) = prefs.edit().putInt("key_streak", v).apply()
    fun isPastBedtime(): Boolean {
        val h = Calendar.getInstance().get(Calendar.HOUR_OF_DAY)
        return h >= bedtimeHour || h < wakeHour
    }
}
