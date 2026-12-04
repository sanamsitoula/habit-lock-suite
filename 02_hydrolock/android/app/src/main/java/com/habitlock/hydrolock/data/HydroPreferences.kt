package com.habitlock.hydrolock.data

import android.content.Context
import android.content.SharedPreferences
import java.text.SimpleDateFormat
import java.util.Date
import java.util.Locale

class HydroPreferences(context: Context) {

    private val prefs: SharedPreferences = context.getSharedPreferences("hydrolock_prefs", Context.MODE_PRIVATE)

    var weightKg: Int
        get() = prefs.getInt("weight_kg", 70)
        set(value) = prefs.edit().putInt("weight_kg", value).apply()

    var activityLevel: String
        get() = prefs.getString("activity_level", "moderate") ?: "moderate"
        set(value) = prefs.edit().putString("activity_level", value).apply()

    var dailyGoalMl: Int
        get() = prefs.getInt("daily_goal_ml", 2500)
        set(value) = prefs.edit().putInt("daily_goal_ml", value).apply()

    var intervalMinutes: Int
        get() = prefs.getInt("interval_minutes", 90)
        set(value) = prefs.edit().putInt("interval_minutes", value).apply()

    var activeStartHour: Int
        get() = prefs.getInt("active_start_hour", 8)
        set(value) = prefs.edit().putInt("active_start_hour", value).apply()

    var activeEndHour: Int
        get() = prefs.getInt("active_end_hour", 22)
        set(value) = prefs.edit().putInt("active_end_hour", value).apply()

    var isThirstyOverdue: Boolean
        get() = prefs.getBoolean("is_thirsty_overdue", false)
        set(value) = prefs.edit().putBoolean("is_thirsty_overdue", value).apply()

    var streakDays: Int
        get() = prefs.getInt("streak_days", 5)
        set(value) = prefs.edit().putInt("streak_days", value).apply()

    var lockedPackages: Set<String>
        get() = prefs.getStringSet("locked_packages", setOf(
            "com.instagram.android",
            "com.zhiliaoapp.musically",
            "com.google.android.youtube",
            "com.twitter.android"
        )) ?: emptySet()
        set(value) = prefs.edit().putStringSet("locked_packages", value).apply()

    private val todayKey: String
        get() = SimpleDateFormat("yyyy-MM-dd", Locale.US).format(Date())

    var todayLoggedMl: Int
        get() = prefs.getInt("logged_ml_$todayKey", 1250)
        set(value) = prefs.edit().putInt("logged_ml_$todayKey", value).apply()

    fun logDrink(ml: Int) {
        val updated = todayLoggedMl + ml
        todayLoggedMl = updated
        isThirstyOverdue = false
        if (updated >= dailyGoalMl) {
            streakDays += 1
        }
    }

    fun calculateGoalFromWeight(kg: Int, active: String, hotClimate: Boolean): Int {
        var base = kg * 35
        base += when (active.lowercase()) {
            "high" -> 600
            "moderate" -> 350
            else -> 0
        }
        if (hotClimate) base += 300
        return base.coerceIn(1500, 4000)
    }
}
