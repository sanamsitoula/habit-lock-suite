package com.habitlock.hydrolock.data

data class DrinkRecord(
    val id: Long = System.currentTimeMillis(),
    val timestamp: Long = System.currentTimeMillis(),
    val amountMl: Int = 250,
    val isVerifiedByPhoto: Boolean = true,
    val differenceScore: Float = 0.12f,
    val containerType: String = "bottle"
)

data class DaySummary(
    val date: String,
    val totalMl: Int,
    val goalMl: Int,
    val goalAchieved: Boolean
)
