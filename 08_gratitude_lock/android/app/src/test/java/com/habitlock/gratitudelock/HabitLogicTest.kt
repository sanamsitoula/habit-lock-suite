package com.habitlock.gratitudelock

import com.habitlock.gratitudelock.data.GratitudeEntry
import org.junit.Assert.assertEquals
import org.junit.Test

class HabitLogicTest {
    @Test
    fun gratitudeEntryStoresThreeItems() {
        val e = GratitudeEntry(1L, "2026-12-04", "Family health today", "Morning warm tea", "Quiet sunrise walk", "happy")
        assertEquals("2026-12-04", e.date)
        assertEquals("Family health today", e.item1)
    }
}
