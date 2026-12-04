package com.habitlock.versegate

import com.habitlock.versegate.data.RecitationRecord
import com.habitlock.versegate.data.Verse
import org.junit.Assert.assertEquals
import org.junit.Assert.assertTrue
import org.junit.Test

class HabitLogicTest {
    @Test
    fun verseAndRecitationModelsValidate() {
        val v = Verse("v1", "Psalm 23:1", "WEB", "The Lord is my shepherd", "Daily trust", "morning", 1)
        val r = RecitationRecord(1L, 2L, "v1", 0.92f, true)
        assertEquals("WEB", v.translation)
        assertTrue(r.passed)
    }
}
