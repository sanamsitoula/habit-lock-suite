package com.habitlock.versegate.data

data class Verse(
    val id: String,
    val reference: String,
    val translation: String = "WEB",
    val text: String,
    val reflection: String,
    val planId: String,
    val order: Int
)

data class RecitationRecord(
    val id: Long = System.currentTimeMillis(),
    val timestamp: Long = System.currentTimeMillis(),
    val verseId: String,
    val accuracy: Float,
    val passed: Boolean
)

data class MemorizedVerse(
    val verseId: String,
    val reference: String,
    val text: String,
    val timesRecited: Int,
    val nextReviewDate: Long
)

data class PrayerNote(
    val id: Long = System.currentTimeMillis(),
    val timestamp: Long = System.currentTimeMillis(),
    val content: String
)
