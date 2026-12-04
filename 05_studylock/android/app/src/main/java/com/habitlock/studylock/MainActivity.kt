package com.habitlock.studylock
import android.content.Intent
import android.os.Bundle
import android.widget.Button
import android.widget.TextView
import androidx.appcompat.app.AppCompatActivity
import com.habitlock.studylock.data.StudyPreferences
import com.habitlock.studylock.ui.PomodoroActivity
class MainActivity : AppCompatActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_main)
        val prefs = StudyPreferences(this)
        findViewById<TextView>(R.id.tvReward)?.text = "${prefs.rewardMinutes} min Play Time"
        findViewById<TextView>(R.id.tvStreak)?.text = "${prefs.studyStreakDays} Day Study Streak 🦉"
        findViewById<Button>(R.id.btnStartPomodoro)?.setOnClickListener {
            startActivity(Intent(this, PomodoroActivity::class.java))
        }
    }
}
