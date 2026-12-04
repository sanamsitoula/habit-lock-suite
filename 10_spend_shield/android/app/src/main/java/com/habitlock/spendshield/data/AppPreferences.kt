package com.habitlock.spendshield.data

import android.content.Context
import android.content.SharedPreferences

class AppPreferences(context: Context) {
    private val prefs: SharedPreferences = context.getSharedPreferences("spendshield_prefs", Context.MODE_PRIVATE)

    var walletMinutes: Int
        get() = prefs.getInt("wallet_minutes", 15)
        set(value) = prefs.edit().putInt("wallet_minutes", value).apply()

    var streakDays: Int
        get() = prefs.getInt("streak_days", 1)
        set(value) = prefs.edit().putInt("streak_days", value).apply()

    var lockedPackages: Set<String>
        get() = prefs.getStringSet("locked_packages", setOf(
            "com.instagram.android",
            "com.zhiliaoapp.musically",
            "com.google.android.youtube",
            "com.twitter.android"
        )) ?: emptySet()
        set(value) = prefs.edit().putStringSet("locked_packages", value).apply()

    fun addMinutes(minutes: Int) {
        walletMinutes += minutes
    }

    fun consumeMinutes(minutes: Int) {
        walletMinutes = (walletMinutes - minutes).coerceAtLeast(0)
    }

    fun incrementStreak() {
        streakDays += 1
    }

    fun resetStreak() {
        streakDays = 0
    }
}
