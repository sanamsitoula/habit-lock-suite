package com.habitlock.sunlight.data

import android.content.ContentValues
import android.content.Context
import android.database.sqlite.SQLiteDatabase
import android.database.sqlite.SQLiteOpenHelper

class SunlightDatabaseHelper(context: Context) : SQLiteOpenHelper(context, "sunlight.db", null, 1) {
    override fun onCreate(db: SQLiteDatabase) {
        db.execSQL("""
            CREATE TABLE sessions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp INTEGER,
                photo_path TEXT,
                outdoor_minutes INTEGER,
                uv_index REAL,
                energy_rating INTEGER,
                verified INTEGER
            )
        """.trimIndent())
        db.execSQL("CREATE TABLE locked_apps (package_name TEXT PRIMARY KEY, is_locked INTEGER)")
        db.execSQL("INSERT INTO locked_apps VALUES ('com.instagram.android', 1), ('com.zhiliaoapp.musically', 1), ('com.google.android.youtube', 1)")
    }

    override fun onUpgrade(db: SQLiteDatabase, oldVersion: Int, newVersion: Int) {
        db.execSQL("DROP TABLE IF EXISTS sessions")
        db.execSQL("DROP TABLE IF EXISTS locked_apps")
        onCreate(db)
    }

    fun isAppLocked(pkg: String): Boolean {
        val db = readableDatabase
        val c = db.rawQuery("SELECT is_locked FROM locked_apps WHERE package_name = ?", arrayOf(pkg))
        val locked = if (c.moveToFirst()) c.getInt(0) == 1 else false
        c.close()
        return locked
    }
}
