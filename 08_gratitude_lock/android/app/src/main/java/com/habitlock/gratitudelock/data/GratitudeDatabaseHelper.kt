package com.habitlock.gratitudelock.data
import android.content.ContentValues
import android.content.Context
import android.database.sqlite.SQLiteDatabase
import android.database.sqlite.SQLiteOpenHelper
class GratitudeDatabaseHelper(context: Context) : SQLiteOpenHelper(context, "gratitude.db", null, 1) {
    override fun onCreate(db: SQLiteDatabase) {
        db.execSQL("CREATE TABLE entries (id INTEGER PRIMARY KEY, date TEXT, item1 TEXT, item2 TEXT, item3 TEXT, mood TEXT)")
        db.execSQL("CREATE TABLE locked_apps (package_name TEXT PRIMARY KEY, is_locked INTEGER)")
        db.execSQL("INSERT INTO locked_apps VALUES ('com.instagram.android', 1), ('com.zhiliaoapp.musically', 1)")
    }
    override fun onUpgrade(db: SQLiteDatabase, o: Int, n: Int) { db.execSQL("DROP TABLE IF EXISTS entries"); onCreate(db) }
    fun saveEntry(i1: String, i2: String, i3: String, mood: String) {
        val db = writableDatabase
        val cv = ContentValues().apply { put("date", "Today"); put("item1", i1); put("item2", i2); put("item3", i3); put("mood", mood) }
        db.insert("entries", null, cv); db.close()
    }
}
