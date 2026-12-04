package com.habitlock.studylock.ui
import android.os.Bundle
import android.widget.Button
import android.widget.TextView
import android.widget.Toast
import androidx.appcompat.app.AppCompatActivity
import com.habitlock.studylock.R
import com.habitlock.studylock.data.StudyPreferences
class QuizActivity : AppCompatActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_quiz)
        findViewById<Button>(R.id.btnPassQuiz)?.setOnClickListener {
            val prefs = StudyPreferences(this)
            prefs.rewardMinutes += 25
            prefs.studyStreakDays++
            Toast.makeText(this, "Quiz passed! +25m play time awarded.", Toast.LENGTH_LONG).show()
            finish()
        }
    }
}
