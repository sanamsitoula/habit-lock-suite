package com.habitlock.spendshield.data
import android.content.ContentValues
import android.content.Context
import android.database.sqlite.SQLiteDatabase
import android.database.sqlite.SQLiteOpenHelper
class SpendDatabaseHelper(context: Context) : SQLiteOpenHelper(context, "spendshield.db", null, 1) {
    override fun onCreate(db: SQLiteDatabase) {
        db.execSQL("CREATE TABLE pauses (id INTEGER PRIMARY KEY, item TEXT, amount REAL, currency TEXT, decision TEXT)")
        db.execSQL("CREATE TABLE locked_apps (package_name TEXT PRIMARY KEY, is_locked INTEGER)")
        db.execSQL("INSERT INTO locked_apps VALUES ('com.amazon.mShop.android.shopping', 1), ('com.daraz.android', 1)")
    }
    override fun onUpgrade(db: SQLiteDatabase, o: Int, n: Int) { db.execSQL("DROP TABLE IF EXISTS pauses"); onCreate(db) }
    fun recordSaved(item: String, amount: Double) {
        val db = writableDatabase
        val cv = ContentValues().apply { put("item", item); put("amount", amount); put("currency", "NPR"); put("decision", "SKIPPED") }
        db.insert("pauses", null, cv); db.close()
    }
}
