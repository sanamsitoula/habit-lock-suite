package com.habitlock.unlock.data

enum class MissionType(val id: String, val displayName: String, val defaultRewardMinutes: Int) {
    SQUATS("squats", "Squats", 15),
    PUSHUPS("pushups", "Push-ups", 15),
    WALK("walk", "500 Steps", 10),
    READ("read", "Focused Reading", 10),
    BREATHE("breathe", "Guided Breathing", 5);

    companion object {
        fun fromId(id: String): MissionType = values().firstOrNull { it.id == id } ?: SQUATS
    }
}

data class Mission(
    val type: MissionType,
    val title: String,
    val subtitle: String,
    val rewardMinutes: Int,
    val requirementText: String,
    val difficulty: String,
    val iconName: String
)

data class MissionRecord(
    val id: Long = System.currentTimeMillis(),
    val timestamp: Long = System.currentTimeMillis(),
    val missionType: String,
    val repsOrSteps: Int,
    val minutesEarned: Int
)

data class LockedApp(
    val packageName: String,
    val appName: String,
    val isLocked: Boolean = true
)

data class DailyUsageStat(
    val date: String,
    val screenMinutes: Int,
    val minutesEarned: Int,
    val missionsCompleted: Int,
    val underGoal: Boolean
)

data class TimeWallet(
    val balanceMinutes: Int,
    val dailyGoalMinutes: Int,
    val freeAllowanceMinutes: Int,
    val streakDays: Int
)
