package com.habitlock.sunlight

import com.habitlock.sunlight.data.SkySession
import org.junit.Assert.assertEquals
import org.junit.Assert.assertTrue
import org.junit.Test

class HabitLogicTest {
    @Test
    fun skySessionStoresOutdoorMinutesAndVerification() {
        val session = SkySession(1L, 100L, "", 10, 2.0f, 5, true)
        assertEquals(10, session.outdoorMinutes)
        assertTrue(session.verified)
    }
}
