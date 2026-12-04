package com.habitlock.unlock.data

import android.content.ContentValues
import android.content.Context
import android.database.sqlite.SQLiteDatabase
import android.database.sqlite.SQLiteOpenHelper
import java.text.SimpleDateFormat
import java.util.Date
import java.util.Locale

class UnlockDatabaseHelper(context: Context) : SQLiteOpenHelper(context, DATABASE_NAME, null, DATABASE_VERSION) {

    companion object {
        const val DATABASE_NAME = "unlock_habits.db"
        const val DATABASE_VERSION = 1

        const val TABLE_MISSIONS = "missions_completed"
        const val TABLE_LEDGER = "wallet_ledger"
        const val TABLE_USAGE = "daily_usage"
        const val TABLE_LOCKED_APPS = "locked_apps"
    }

    override fun onCreate(db: SQLiteDatabase) {
        db.execSQL("""
            CREATE TABLE $TABLE_MISSIONS (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp INTEGER,
                mission_type TEXT,
                reps_or_steps INTEGER,
                minutes_earned INTEGER
            )
        """.trimIndent())

        db.execSQL("""
            CREATE TABLE $TABLE_LEDGER (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp INTEGER,
                transaction_type TEXT,
                minutes INTEGER,
                reason TEXT
            )
        """.trimIndent())

        db.execSQL("""
            CREATE TABLE $TABLE_USAGE (
                date TEXT PRIMARY KEY,
                screen_minutes INTEGER,
                minutes_earned INTEGER,
                missions_completed INTEGER,
                under_goal INTEGER
            )
        """.trimIndent())

        db.execSQL("""
            CREATE TABLE $TABLE_LOCKED_APPS (
                package_name TEXT PRIMARY KEY,
                app_name TEXT,
                is_locked INTEGER
            )
        """.trimIndent())

        // Seed default popular distracting apps
        insertDefaultApps(db)
    }

    private fun insertDefaultApps(db: SQLiteDatabase) {
        val defaultApps = listOf(
            Triple("com.instagram.android", "Instagram", 1),
            Triple("com.zhiliaoapp.musically", "TikTok", 1),
            Triple("com.google.android.youtube", "YouTube", 1),
            Triple("com.twitter.android", "X (Twitter)", 1),
            Triple("com.snapchat.android", "Snapchat", 1),
            Triple("com.reddit.frontpage", "Reddit", 1)
        )
        for (app in defaultApps) {
            val cv = ContentValues().apply {
                put("package_name", app.first)
                put("app_name", app.second)
                put("is_locked", app.third)
            }
            db.insertWithOnConflict(TABLE_LOCKED_APPS, null, cv, SQLiteDatabase.CONFLICT_IGNORE)
        }
    }

    override fun onUpgrade(db: SQLiteDatabase, oldVersion: Int, newVersion: Int) {
        db.execSQL("DROP TABLE IF EXISTS $TABLE_MISSIONS")
        db.execSQL("DROP TABLE IF EXISTS $TABLE_LEDGER")
        db.execSQL("DROP TABLE IF EXISTS $TABLE_USAGE")
        db.execSQL("DROP TABLE IF EXISTS $TABLE_LOCKED_APPS")
        onCreate(db)
    }

    fun recordCompletedMission(missionType: String, repsOrSteps: Int, minutesEarned: Int): Long {
        val db = writableDatabase
        val cv = ContentValues().apply {
            put("timestamp", System.currentTimeMillis())
            put("mission_type", missionType)
            put("reps_or_steps", repsOrSteps)
            put("minutes_earned", minutesEarned)
        }
        val id = db.insert(TABLE_MISSIONS, null, cv)
        recordLedger("EARNED", minutesEarned, "Completed $missionType")
        db.close()
        return id
    }

    fun recordLedger(type: String, minutes: Int, reason: String) {
        val db = writableDatabase
        val cv = ContentValues().apply {
            put("timestamp", System.currentTimeMillis())
            put("transaction_type", type)
            put("minutes", minutes)
            put("reason", reason)
        }
        db.insert(TABLE_LEDGER, null, cv)
        db.close()
    }

    fun getTodayMissionsCount(): Int {
        val db = readableDatabase
        val startOfDay = getStartOfDayTimestamp()
        val cursor = db.rawQuery(
            "SELECT COUNT(*) FROM $TABLE_MISSIONS WHERE timestamp >= ?",
            arrayOf(startOfDay.toString())
        )
        var count = 0
        if (cursor.moveToFirst()) {
            count = cursor.getInt(0)
        }
        cursor.close()
        db.close()
        return count
    }

    fun getTodayMinutesEarned(): Int {
        val db = readableDatabase
        val startOfDay = getStartOfDayTimestamp()
        val cursor = db.rawQuery(
            "SELECT SUM(minutes_earned) FROM $TABLE_MISSIONS WHERE timestamp >= ?",
            arrayOf(startOfDay.toString())
        )
        var total = 0
        if (cursor.moveToFirst()) {
            total = cursor.getInt(0)
        }
        cursor.close()
        db.close()
        return total
    }

    fun getRecentMissions(limit: Int = 10): List<MissionRecord> {
        val list = mutableListOf<MissionRecord>()
        val db = readableDatabase
        val cursor = db.rawQuery(
            "SELECT id, timestamp, mission_type, reps_or_steps, minutes_earned FROM $TABLE_MISSIONS ORDER BY timestamp DESC LIMIT ?",
            arrayOf(limit.toString())
        )
        while (cursor.moveToNext()) {
            list.add(
                MissionRecord(
                    id = cursor.getLong(0),
                    timestamp = cursor.getLong(1),
                    missionType = cursor.getString(2),
                    repsOrSteps = cursor.getInt(3),
                    minutesEarned = cursor.getInt(4)
                )
            )
        }
        cursor.close()
        db.close()
        return list
    }

    fun getLockedApps(): List<LockedApp> {
        val list = mutableListOf<LockedApp>()
        val db = readableDatabase
        val cursor = db.rawQuery("SELECT package_name, app_name, is_locked FROM $TABLE_LOCKED_APPS", null)
        while (cursor.moveToNext()) {
            list.add(
                LockedApp(
                    packageName = cursor.getString(0),
                    appName = cursor.getString(1),
                    isLocked = cursor.getInt(2) == 1
                )
            )
        }
        cursor.close()
        db.close()
        return list
    }

    fun setAppLocked(packageName: String, appName: String, isLocked: Boolean) {
        val db = writableDatabase
        val cv = ContentValues().apply {
            put("package_name", packageName)
            put("app_name", appName)
            put("is_locked", if (isLocked) 1 else 0)
        }
        db.insertWithOnConflict(TABLE_LOCKED_APPS, null, cv, SQLiteDatabase.CONFLICT_REPLACE)
        db.close()
    }

    fun isAppLocked(packageName: String): Boolean {
        val db = readableDatabase
        val cursor = db.rawQuery(
            "SELECT is_locked FROM $TABLE_LOCKED_APPS WHERE package_name = ?",
            arrayOf(packageName)
        )
        var locked = false
        if (cursor.moveToFirst()) {
            locked = cursor.getInt(0) == 1
        }
        cursor.close()
        db.close()
        return locked
    }

    private fun getStartOfDayTimestamp(): Long {
        val cal = java.util.Calendar.getInstance()
        cal.set(java.util.Calendar.HOUR_OF_DAY, 0)
        cal.set(java.util.Calendar.MINUTE, 0)
        cal.set(java.util.Calendar.SECOND, 0)
        cal.set(java.util.Calendar.MILLISECOND, 0)
        return cal.timeInMillis
    }
}
