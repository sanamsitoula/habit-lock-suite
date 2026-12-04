package com.habitlock.studylock.data
import android.content.Context
import android.database.sqlite.SQLiteDatabase
import android.database.sqlite.SQLiteOpenHelper
class StudyDatabaseHelper(context: Context) : SQLiteOpenHelper(context, "studylock.db", null, 1) {
    override fun onCreate(db: SQLiteDatabase) {
        db.execSQL("CREATE TABLE sessions (id INTEGER PRIMARY KEY, subject TEXT, minutes INTEGER, completed INTEGER)")
        db.execSQL("CREATE TABLE locked_apps (package_name TEXT PRIMARY KEY, is_locked INTEGER)")
        db.execSQL("INSERT INTO locked_apps VALUES ('com.google.android.youtube', 1), ('com.zhiliaoapp.musically', 1)")
    }
    override fun onUpgrade(db: SQLiteDatabase, o: Int, n: Int) { db.execSQL("DROP TABLE IF EXISTS sessions"); onCreate(db) }
    fun isAppLocked(pkg: String): Boolean {
        val db = readableDatabase
        val c = db.rawQuery("SELECT is_locked FROM locked_apps WHERE package_name = ?", arrayOf(pkg))
        val l = if (c.moveToFirst()) c.getInt(0) == 1 else false
        c.close(); return l
    }
}
