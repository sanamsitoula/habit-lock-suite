package com.habitlock.studylock.data
data class StudySession(val id: Long = System.currentTimeMillis(), val subject: String, val minutes: Int, val completed: Boolean)
data class QuizQuestion(val question: String, val options: List<String>, val correctIndex: Int, val explanation: String)
