package com.habitlock.unlock.ui

import android.content.Intent
import android.os.Bundle
import android.os.CountDownTimer
import android.widget.Button
import android.widget.ImageButton
import android.widget.TextView
import androidx.appcompat.app.AppCompatActivity
import com.habitlock.unlock.R
import com.habitlock.unlock.engine.FaceDownSensorEngine

class ReaderActivity : AppCompatActivity(), FaceDownSensorEngine.StillnessListener {

    private lateinit var tvTimer: TextView
    private lateinit var tvArticleContent: TextView
    private lateinit var sensorEngine: FaceDownSensorEngine
    private var countDownTimer: CountDownTimer? = null
    private var secondsLeft = 300 // 5 minutes

    private val articles = listOf(
        "THE NEUROSCIENCE OF THE DOOMSCROLL\n\nEvery time you swipe down on TikTok or Instagram, your brain receives a variable-ratio schedule of reinforcement—the exact psychological mechanism used by Las Vegas slot machines.\n\nDopamine is not the molecule of pleasure; it is the molecule of anticipation. When you don't know whether the next swipe will be boring or exhilarating, your striatum floods with dopamine, keeping you locked in the loop.\n\nBy completing a physical mission before opening an app, you break the unconscious loop and restore executive prefrontal control.",
        "DEEP WORK AND FRICTION\n\nHuman willpower is an exhaustible daily resource. When distraction is zero-friction (one tap to open an infinite feed), distraction wins 100% of the time.\n\nUnlock introduces deliberate physical friction: 20 squats or 500 steps. This friction doesn't forbid your entertainment—it forces your brain to weigh the true cost of consumption.",
        "THE RECOVERY PROTOCOL\n\nAfter deep focus, passive scrolling does not rest your brain. It floods your sensory cortex with rapid visual cuts, preventing synaptic consolidation.\n\nReal mental restoration requires either low-stimulation stillness, rhythmic physical movement, or exposure to natural sunlight."
    )

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_reader)

        findViewById<ImageButton>(R.id.btnBackReader)?.setOnClickListener { finish() }
        tvTimer = findViewById(R.id.tvReaderTimer)
        tvArticleContent = findViewById(R.id.tvReaderText)

        tvArticleContent.text = articles.random()

        sensorEngine = FaceDownSensorEngine(this)
        sensorEngine.start(this)

        startTimer()
    }

    private fun startTimer() {
        countDownTimer = object : CountDownTimer((secondsLeft * 1000).toLong(), 1000) {
            override fun onTick(millisUntilFinished: Long) {
                val sec = millisUntilFinished / 1000
                tvTimer.text = String.format("%02d:%02d", sec / 60, sec % 60)
            }

            override fun onFinish() {
                val intent = Intent(this@ReaderActivity, MissionSuccessActivity::class.java).apply {
                    putExtra("MISSION_TITLE", "Focused Reading")
                    putExtra("REWARD_MINUTES", 10)
                    putExtra("REPS_OR_STEPS", 5)
                }
                startActivity(intent)
                finish()
            }
        }.start()
    }

    override fun onStillnessStateChanged(isStillOrFaceDown: Boolean) {
        // Accelerometer stillness verification feedback if needed
    }

    override fun onDestroy() {
        super.onDestroy()
        sensorEngine.stop()
        countDownTimer?.cancel()
    }
}
