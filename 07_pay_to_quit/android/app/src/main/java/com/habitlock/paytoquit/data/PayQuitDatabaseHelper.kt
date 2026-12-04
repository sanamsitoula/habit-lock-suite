package com.habitlock.paytoquit.data
import android.content.Context
import android.database.sqlite.SQLiteDatabase
import android.database.sqlite.SQLiteOpenHelper
class PayQuitDatabaseHelper(context: Context) : SQLiteOpenHelper(context, "paytoquit.db", null, 1) {
    override fun onCreate(db: SQLiteDatabase) {
        db.execSQL("CREATE TABLE commitments (id TEXT PRIMARY KEY, title TEXT, target INTEGER, stake INTEGER, charity TEXT, status TEXT)")
        db.execSQL("INSERT INTO commitments VALUES ('c1', 'Gym 4x / week', 4, 40, 'Clean Water Fund', 'ACTIVE')")
    }
    override fun onUpgrade(db: SQLiteDatabase, o: Int, n: Int) { db.execSQL("DROP TABLE IF EXISTS commitments"); onCreate(db) }
}
