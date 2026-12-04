package com.habitlock.studylock

import com.habitlock.studylock.data.QuizQuestion
import com.habitlock.studylock.data.StudySession
import org.junit.Assert.assertEquals
import org.junit.Assert.assertTrue
import org.junit.Test

class HabitLogicTest {
    @Test
    fun studySessionAndQuizModelsWork() {
        val s = StudySession(1L, "Physics", 25, true)
        val q = QuizQuestion("2+2?", listOf("3", "4"), 1, "Arithmetic")
        assertTrue(s.completed)
        assertEquals(1, q.correctIndex)
    }
}
