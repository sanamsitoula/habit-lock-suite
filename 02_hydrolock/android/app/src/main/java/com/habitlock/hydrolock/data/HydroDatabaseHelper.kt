package com.habitlock.hydrolock.data

import android.content.ContentValues
import android.content.Context
import android.database.sqlite.SQLiteDatabase
import android.database.sqlite.SQLiteOpenHelper
import java.text.SimpleDateFormat
import java.util.Date
import java.util.Locale

class HydroDatabaseHelper(context: Context) : SQLiteOpenHelper(context, DATABASE_NAME, null, DATABASE_VERSION) {

    companion object {
        const val DATABASE_NAME = "hydrolock.db"
        const val DATABASE_VERSION = 1

        const val TABLE_DRINKS = "drinks"
        const val COL_ID = "id"
        const val COL_TIMESTAMP = "timestamp"
        const val COL_AMOUNT_ML = "amount_ml"
        const val COL_VERIFIED = "verified"
        const val COL_DIFF_SCORE = "diff_score"
        const val COL_CONTAINER = "container"
    }

    override fun onCreate(db: SQLiteDatabase) {
        val createTable = """
            CREATE TABLE $TABLE_DRINKS (
                $COL_ID INTEGER PRIMARY KEY AUTOINCREMENT,
                $COL_TIMESTAMP INTEGER,
                $COL_AMOUNT_ML INTEGER,
                $COL_VERIFIED INTEGER,
                $COL_DIFF_SCORE REAL,
                $COL_CONTAINER TEXT
            )
        """.trimIndent()
        db.execSQL(createTable)
    }

    override fun onUpgrade(db: SQLiteDatabase, oldVersion: Int, newVersion: Int) {
        db.execSQL("DROP TABLE IF EXISTS $TABLE_DRINKS")
        onCreate(db)
    }

    fun insertDrink(amountMl: Int, verified: Boolean, diffScore: Float, container: String): Long {
        val db = writableDatabase
        val values = ContentValues().apply {
            put(COL_TIMESTAMP, System.currentTimeMillis())
            put(COL_AMOUNT_ML, amountMl)
            put(COL_VERIFIED, if (verified) 1 else 0)
            put(COL_DIFF_SCORE, diffScore)
            put(COL_CONTAINER, container)
        }
        val id = db.insert(TABLE_DRINKS, null, values)
        db.close()
        return id
    }

    fun getTodayTotalMl(): Int {
        val db = readableDatabase
        val startOfDay = getStartOfDayTimestamp()
        val cursor = db.rawQuery(
            "SELECT SUM($COL_AMOUNT_ML) FROM $TABLE_DRINKS WHERE $COL_TIMESTAMP >= ?",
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

    fun getRecentDrinks(limit: Int = 20): List<DrinkRecord> {
        val list = mutableListOf<DrinkRecord>()
        val db = readableDatabase
        val cursor = db.rawQuery(
            "SELECT * FROM $TABLE_DRINKS ORDER BY $COL_TIMESTAMP DESC LIMIT ?",
            arrayOf(limit.toString())
        )
        if (cursor.moveToFirst()) {
            do {
                val id = cursor.getLong(cursor.getColumnIndexOrThrow(COL_ID))
                val ts = cursor.getLong(cursor.getColumnIndexOrThrow(COL_TIMESTAMP))
                val ml = cursor.getInt(cursor.getColumnIndexOrThrow(COL_AMOUNT_ML))
                val ver = cursor.getInt(cursor.getColumnIndexOrThrow(COL_VERIFIED)) == 1
                val diff = cursor.getFloat(cursor.getColumnIndexOrThrow(COL_DIFF_SCORE))
                val cont = cursor.getString(cursor.getColumnIndexOrThrow(COL_CONTAINER))
                list.add(DrinkRecord(id, ts, ml, ver, diff, cont))
            } while (cursor.moveToNext())
        }
        cursor.close()
        db.close()
        return list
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
