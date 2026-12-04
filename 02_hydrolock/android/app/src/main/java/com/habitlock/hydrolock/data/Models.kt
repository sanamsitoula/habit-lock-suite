package com.habitlock.hydrolock.data

data class HabitMission(
    val id: String,
    val title: String,
    val description: String,
    val rewardMinutes: Int,
    val difficulty: String
)

data class LockSession(
    val packageName: String,
    val timestamp: Long,
    val lockedReason: String,
    val unlockedByMission: Boolean
)

data class UserProfile(
    val dailyGoalMinutes: Int,
    val currentStreak: Int,
    val longestStreak: Int,
    val isPremium: Boolean
)
