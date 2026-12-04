package com.habitlock.unlock.engine

import android.content.Context
import com.habitlock.unlock.data.AppPreferences
import com.habitlock.unlock.data.UnlockDatabaseHelper

object TimeWalletManager {

    fun getMinutes(context: Context): Int {
        return AppPreferences(context).walletMinutes
    }

    fun addMinutes(context: Context, minutes: Int, missionName: String) {
        val prefs = AppPreferences(context)
        prefs.addMinutes(minutes)
        prefs.incrementStreak()
        val db = UnlockDatabaseHelper(context)
        db.recordLedger("EARNED", minutes, missionName)
    }

    fun deductMinute(context: Context, appName: String): Boolean {
        val prefs = AppPreferences(context)
        val success = prefs.consumeMinute()
        if (success) {
            val db = UnlockDatabaseHelper(context)
            db.recordLedger("SPENT", 1, "Browsing $appName")
        }
        return success
    }
}
