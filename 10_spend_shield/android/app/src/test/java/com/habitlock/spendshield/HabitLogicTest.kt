package com.habitlock.spendshield

import com.habitlock.spendshield.data.ImpulsePause
import org.junit.Assert.assertEquals
import org.junit.Test

class HabitLogicTest {
    @Test
    fun impulsePauseRecordsCurrencyAndDecision() {
        val p = ImpulsePause(1L, "Gadget", 3500.0, "NPR", "skipped")
        assertEquals("skipped", p.decision)
        assertEquals(3500.0, p.amount, 0.01)
    }
}
