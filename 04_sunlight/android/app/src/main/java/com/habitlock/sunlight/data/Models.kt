package com.habitlock.sunlight.data

data class SkySession(
    val id: Long = System.currentTimeMillis(),
    val timestamp: Long = System.currentTimeMillis(),
    val photoPath: String,
    val outdoorMinutes: Int,
    val uvIndex: Float,
    val energyRating: Int,
    val verified: Boolean
)
