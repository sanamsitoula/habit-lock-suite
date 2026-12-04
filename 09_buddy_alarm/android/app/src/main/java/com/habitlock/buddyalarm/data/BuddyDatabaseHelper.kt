package com.habitlock.buddyalarm.data
import android.content.Context
import android.database.sqlite.SQLiteDatabase
import android.database.sqlite.SQLiteOpenHelper
class BuddyDatabaseHelper(context: Context) : SQLiteOpenHelper(context, "buddyalarm.db", null, 1) {
    override fun onCreate(db: SQLiteDatabase) {
        db.execSQL("CREATE TABLE squads (id TEXT PRIMARY KEY, name TEXT, alarm_time TEXT, streak INTEGER)")
        db.execSQL("INSERT INTO squads VALUES ('s1', '5 AM Club', '05:30', 12)")
    }
    override fun onUpgrade(db: SQLiteDatabase, o: Int, n: Int) { db.execSQL("DROP TABLE IF EXISTS squads"); onCreate(db) }
}
