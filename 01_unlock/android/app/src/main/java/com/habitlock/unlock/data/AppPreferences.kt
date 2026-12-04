package com.habitlock.unlock.data

import android.content.Context
import android.content.SharedPreferences
import java.text.SimpleDateFormat
import java.util.Date
import java.util.Locale

class AppPreferences(context: Context) {

    private val prefs: SharedPreferences = context.getSharedPreferences("unlock_prefs", Context.MODE_PRIVATE)

    companion object {
        private const val KEY_WALLET_MINUTES = "key_wallet_minutes"
        private const val KEY_STREAK_DAYS = "key_streak_days"
        private const val KEY_DAILY_GOAL = "key_daily_goal_minutes"
        private const val KEY_FREE_ALLOWANCE = "key_free_allowance_minutes"
        private const val KEY_ONBOARDING_DONE = "key_onboarding_done"
        private const val KEY_PRO_USER = "key_is_pro_user"
        private const val KEY_EMERGENCY_COUNT = "key_emergency_count"
        private const val KEY_EMERGENCY_DATE = "key_emergency_date"
        private const val KEY_SCHEDULE_ENABLED = "key_schedule_enabled"
        private const val KEY_SCHEDULE_START = "key_schedule_start"
        private const val KEY_SCHEDULE_END = "key_schedule_end"
    }

    var walletMinutes: Int
        get() = prefs.getInt(KEY_WALLET_MINUTES, 15)
        set(value) = prefs.edit().putInt(KEY_WALLET_MINUTES, value.coerceAtLeast(0)).apply()

    var streakDays: Int
        get() = prefs.getInt(KEY_STREAK_DAYS, 3)
        set(value) = prefs.edit().putInt(KEY_STREAK_DAYS, value).apply()

    var dailyGoalMinutes: Int
        get() = prefs.getInt(KEY_DAILY_GOAL, 60)
        set(value) = prefs.edit().putInt(KEY_DAILY_GOAL, value).apply()

    var freeAllowanceMinutes: Int
        get() = prefs.getInt(KEY_FREE_ALLOWANCE, 15)
        set(value) = prefs.edit().putInt(KEY_FREE_ALLOWANCE, value).apply()

    var isOnboardingDone: Boolean
        get() = prefs.getBoolean(KEY_ONBOARDING_DONE, false)
        set(value) = prefs.edit().putBoolean(KEY_ONBOARDING_DONE, value).apply()

    var isProUser: Boolean
        get() = prefs.getBoolean(KEY_PRO_USER, false)
        set(value) = prefs.edit().putBoolean(KEY_PRO_USER, value).apply()

    var isScheduleEnabled: Boolean
        get() = prefs.getBoolean(KEY_SCHEDULE_ENABLED, true)
        set(value) = prefs.edit().putBoolean(KEY_SCHEDULE_ENABLED, value).apply()

    var scheduleStartHour: Int
        get() = prefs.getInt(KEY_SCHEDULE_START, 9)
        set(value) = prefs.edit().putInt(KEY_SCHEDULE_START, value).apply()

    var scheduleEndHour: Int
        get() = prefs.getInt(KEY_SCHEDULE_END, 23)
        set(value) = prefs.edit().putInt(KEY_SCHEDULE_END, value).apply()

    fun addMinutes(minutes: Int) {
        walletMinutes += minutes
    }

    fun consumeMinute(): Boolean {
        return if (walletMinutes > 0) {
            walletMinutes--
            true
        } else {
            false
        }
    }

    fun incrementStreak() {
        streakDays++
    }

    fun breakStreak() {
        streakDays = 0
    }

    fun canUseEmergencyUnlock(): Boolean {
        val today = SimpleDateFormat("yyyyMMdd", Locale.getDefault()).format(Date())
        val savedDate = prefs.getString(KEY_EMERGENCY_DATE, "")
        val count = if (today == savedDate) prefs.getInt(KEY_EMERGENCY_COUNT, 0) else 0
        return count < 2
    }

    fun recordEmergencyUnlock() {
        val today = SimpleDateFormat("yyyyMMdd", Locale.getDefault()).format(Date())
        val savedDate = prefs.getString(KEY_EMERGENCY_DATE, "")
        val count = if (today == savedDate) prefs.getInt(KEY_EMERGENCY_COUNT, 0) else 0
        prefs.edit()
            .putString(KEY_EMERGENCY_DATE, today)
            .putInt(KEY_EMERGENCY_COUNT, count + 1)
            .apply()
        breakStreak()
    }
}
