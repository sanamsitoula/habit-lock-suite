package com.habitlock.paytoquit

import com.habitlock.paytoquit.data.Commitment
import org.junit.Assert.assertEquals
import org.junit.Test

class HabitLogicTest {
    @Test
    fun commitmentModelRetainsTargetAndStatus() {
        val c = Commitment("c1", "Morning Gym", 4, 40, "Personal Pledge", "active")
        assertEquals(4, c.targetPerWeek)
        assertEquals("active", c.status)
    }
}
