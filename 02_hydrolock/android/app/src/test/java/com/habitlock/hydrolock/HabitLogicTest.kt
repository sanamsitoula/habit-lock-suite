package com.habitlock.hydrolock

import com.habitlock.hydrolock.data.HabitMission
import com.habitlock.hydrolock.data.LockSession
import org.junit.Assert.assertEquals
import org.junit.Assert.assertTrue
import org.junit.Test

class HabitLogicTest {
    @Test
    fun missionAndSessionModelsHoldExpectedFields() {
        val m = HabitMission("m1", "Drink 250ml", "Morning hydration", 15, "easy")
        val s = LockSession("com.example.feed", 123456L, "hydration_due", true)
        assertEquals(15, m.rewardMinutes)
        assertTrue(s.unlockedByMission)
    }
}
