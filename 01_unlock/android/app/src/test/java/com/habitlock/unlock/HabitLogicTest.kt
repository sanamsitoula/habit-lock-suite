package com.habitlock.unlock

import com.habitlock.unlock.data.Mission
import com.habitlock.unlock.data.MissionType
import org.junit.Assert.assertEquals
import org.junit.Test

class HabitLogicTest {
    @Test
    fun missionTypeLookupAndDefaultsWork() {
        assertEquals(MissionType.SQUATS, MissionType.fromId("squats"))
        assertEquals(MissionType.BREATHE, MissionType.fromId("breathe"))
        assertEquals(MissionType.SQUATS, MissionType.fromId("unknown"))
        val mission = Mission(
            type = MissionType.PUSHUPS,
            title = "10 Push-ups",
            subtitle = "Form check",
            rewardMinutes = 15,
            requirementText = "10 reps",
            difficulty = "Medium",
            iconName = "pushups"
        )
        assertEquals(15, mission.rewardMinutes)
        assertEquals("10 reps", mission.requirementText)
    }
}
