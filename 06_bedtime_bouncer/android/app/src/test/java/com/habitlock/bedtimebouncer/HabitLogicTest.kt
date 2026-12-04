package com.habitlock.bedtimebouncer

import com.habitlock.bedtimebouncer.data.NightRecord
import org.junit.Assert.assertEquals
import org.junit.Assert.assertTrue
import org.junit.Test

class HabitLogicTest {
    @Test
    fun nightRecordTracksWinddownAndRating() {
        val n = NightRecord(1L, "2026-12-04", true, 0, 5)
        assertTrue(n.winddownDone)
        assertEquals(5, n.sleepRating)
    }
}
