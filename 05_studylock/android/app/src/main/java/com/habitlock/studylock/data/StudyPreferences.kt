package com.habitlock.studylock.data
import android.content.Context
class StudyPreferences(context: Context) {
    private val prefs = context.getSharedPreferences("studylock_prefs", Context.MODE_PRIVATE)
    var rewardMinutes: Int
        get() = prefs.getInt("key_reward_min", 20)
        set(v) = prefs.edit().putInt("key_reward_min", v).apply()
    var studyStreakDays: Int
        get() = prefs.getInt("key_streak", 4)
        set(v) = prefs.edit().putInt("key_streak", v).apply()
}
