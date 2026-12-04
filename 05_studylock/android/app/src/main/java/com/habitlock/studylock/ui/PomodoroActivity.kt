package com.habitlock.studylock.ui
import android.content.Intent
import android.os.Bundle
import android.os.CountDownTimer
import android.widget.Button
import android.widget.TextView
import androidx.appcompat.app.AppCompatActivity
import com.habitlock.studylock.R
class PomodoroActivity : AppCompatActivity() {
    private var timer: CountDownTimer? = null
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_pomodoro)
        val tvTime = findViewById<TextView>(R.id.tvTimer)
        timer = object : CountDownTimer(1500000, 1000) {
            override fun onTick(ms: Long) { tvTime.text = String.format("%02d:%02d", ms/60000, (ms%60000)/1000) }
            override fun onFinish() { startActivity(Intent(this@PomodoroActivity, QuizActivity::class.java)); finish() }
        }.start()
        findViewById<Button>(R.id.btnTakeQuizEarly)?.setOnClickListener {
            startActivity(Intent(this, QuizActivity::class.java)); finish()
        }
    }
    override fun onDestroy() { super.onDestroy(); timer?.cancel() }
}
