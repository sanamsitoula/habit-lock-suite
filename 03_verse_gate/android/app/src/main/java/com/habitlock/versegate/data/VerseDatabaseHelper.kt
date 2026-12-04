package com.habitlock.versegate.data

import android.content.ContentValues
import android.content.Context
import android.database.sqlite.SQLiteDatabase
import android.database.sqlite.SQLiteOpenHelper

class VerseDatabaseHelper(context: Context) : SQLiteOpenHelper(context, "verse_gate.db", null, 1) {

    override fun onCreate(db: SQLiteDatabase) {
        db.execSQL("""
            CREATE TABLE verses (
                id TEXT PRIMARY KEY,
                reference TEXT,
                translation TEXT,
                text TEXT,
                reflection TEXT,
                plan_id TEXT,
                sort_order INTEGER
            )
        """.trimIndent())

        db.execSQL("""
            CREATE TABLE recitations (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp INTEGER,
                verse_id TEXT,
                accuracy REAL,
                passed INTEGER
            )
        """.trimIndent())

        db.execSQL("""
            CREATE TABLE prayers (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp INTEGER,
                content TEXT
            )
        """.trimIndent())

        db.execSQL("""
            CREATE TABLE locked_apps (
                package_name TEXT PRIMARY KEY,
                app_name TEXT,
                is_locked INTEGER
            )
        """.trimIndent())

        seedDefaultVerses(db)
        seedDefaultLockedApps(db)
    }

    private fun seedDefaultVerses(db: SQLiteDatabase) {
        val list = listOf(
            Verse("v1", "Matthew 6:33", "WEB", "But seek first God's Kingdom and his righteousness, and all these things will be given to you as well.", "Start your day setting eternity before the temporary feed.", "hope", 1),
            Verse("v2", "Philippians 4:6-7", "WEB", "In nothing be anxious, but in everything, by prayer and petition with thanksgiving, let your requests be made known to God.", "Trade digital anxiety for divine peace.", "peace", 2),
            Verse("v3", "Proverbs 3:5-6", "WEB", "Trust in the LORD with all your heart, and don't lean on your own understanding.", "Surrender your steps before checking the world's news.", "wisdom", 3),
            Verse("v4", "Psalm 23:1", "WEB", "The LORD is my shepherd: I shall lack nothing.", "He satisfies your soul before any algorithm can.", "psalms", 4),
            Verse("v5", "John 14:27", "WEB", "Peace I leave with you. My peace I give to you; not as the world gives, give I to you.", "Let His stillness anchor your morning.", "jesus", 5)
        )
        for (v in list) {
            val cv = ContentValues().apply {
                put("id", v.id)
                put("reference", v.reference)
                put("translation", v.translation)
                put("text", v.text)
                put("reflection", v.reflection)
                put("plan_id", v.planId)
                put("sort_order", v.order)
            }
            db.insert("verses", null, cv)
        }
    }

    private fun seedDefaultLockedApps(db: SQLiteDatabase) {
        val apps = listOf(
            Pair("com.instagram.android", "Instagram"),
            Pair("com.zhiliaoapp.musically", "TikTok"),
            Pair("com.google.android.youtube", "YouTube"),
            Pair("com.twitter.android", "X")
        )
        for (a in apps) {
            val cv = ContentValues().apply {
                put("package_name", a.first)
                put("app_name", a.second)
                put("is_locked", 1)
            }
            db.insert("locked_apps", null, cv)
        }
    }

    override fun onUpgrade(db: SQLiteDatabase, oldVersion: Int, newVersion: Int) {
        db.execSQL("DROP TABLE IF EXISTS verses")
        db.execSQL("DROP TABLE IF EXISTS recitations")
        db.execSQL("DROP TABLE IF EXISTS prayers")
        db.execSQL("DROP TABLE IF EXISTS locked_apps")
        onCreate(db)
    }

    fun getTodayVerse(): Verse {
        val db = readableDatabase
        val cursor = db.rawQuery("SELECT id, reference, translation, text, reflection, plan_id, sort_order FROM verses LIMIT 1", null)
        var v = Verse("v1", "Matthew 6:33", "WEB", "Seek first God's kingdom and his righteousness.", "Put God first.", "hope", 1)
        if (cursor.moveToFirst()) {
            v = Verse(
                cursor.getString(0), cursor.getString(1), cursor.getString(2),
                cursor.getString(3), cursor.getString(4), cursor.getString(5), cursor.getInt(6)
            )
        }
        cursor.close()
        return v
    }

    fun recordRecitation(verseId: String, accuracy: Float, passed: Boolean) {
        val db = writableDatabase
        val cv = ContentValues().apply {
            put("timestamp", System.currentTimeMillis())
            put("verse_id", verseId)
            put("accuracy", accuracy)
            put("passed", if (passed) 1 else 0)
        }
        db.insert("recitations", null, cv)
        db.close()
    }

    fun isAppLocked(packageName: String): Boolean {
        val db = readableDatabase
        val cursor = db.rawQuery("SELECT is_locked FROM locked_apps WHERE package_name = ?", arrayOf(packageName))
        var locked = false
        if (cursor.moveToFirst()) {
            locked = cursor.getInt(0) == 1
        }
        cursor.close()
        return locked
    }
}
