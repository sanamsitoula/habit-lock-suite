package com.habitlock.buddyalarm

import com.habitlock.buddyalarm.data.Squad
import org.junit.Assert.assertEquals
import org.junit.Test

class HabitLogicTest {
    @Test
    fun squadModelStoresAlarmAndStreak() {
        val s = Squad("s1", "Morning Club", "06:30", 4, 12)
        assertEquals("06:30", s.alarmTime)
        assertEquals(12, s.streakDays)
    }
}
