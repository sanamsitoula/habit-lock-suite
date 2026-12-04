package com.habitlock.studylock.engine
import com.habitlock.studylock.data.QuizQuestion
class QuizGeneratorEngine {
    fun generateQuestionsFromNotes(notes: String): List<QuizQuestion> {
        return listOf(
            QuizQuestion("What is the primary thesis of the scanned study notes?", listOf("Core principle application", "Unverified opinion", "Historical exception", "Random data"), 0, "Demonstrates core concept comprehension."),
            QuizQuestion("Which mechanism best explains the studied phenomenon?", listOf("Active recall and synthesis", "Passive memorization", "External distraction", "None of the above"), 0, "Consistent with the note's emphasis on mechanism."),
            QuizQuestion("How does this theory connect to subsequent coursework?", listOf("Foundational framework", "Irrelevant detail", "Outdated hypothesis", "Exam filler"), 0, "Serves as the structural anchor for upcoming chapters.")
        )
    }
}
