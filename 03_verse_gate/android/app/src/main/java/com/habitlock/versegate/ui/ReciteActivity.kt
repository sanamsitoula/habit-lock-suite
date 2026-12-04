package com.habitlock.versegate.ui

import android.Manifest
import android.content.pm.PackageManager
import android.os.Bundle
import android.widget.Button
import android.widget.TextView
import android.widget.Toast
import androidx.appcompat.app.AppCompatActivity
import androidx.core.app.ActivityCompat
import androidx.core.content.ContextCompat
import com.habitlock.versegate.R
import com.habitlock.versegate.data.VerseDatabaseHelper
import com.habitlock.versegate.data.VersePreferences
import com.habitlock.versegate.engine.SpeechRecognitionEngine

class ReciteActivity : AppCompatActivity(), SpeechRecognitionEngine.ReciteListener {

    private lateinit var engine: SpeechRecognitionEngine
    private lateinit var db: VerseDatabaseHelper
    private lateinit var prefs: VersePreferences
    private lateinit var tvStatus: TextView
    private lateinit var tvTranscript: TextView
    private var targetVerse = ""

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_recite)

        db = VerseDatabaseHelper(this)
        prefs = VersePreferences(this)
        engine = SpeechRecognitionEngine(this)

        val verse = db.getTodayVerse()
        targetVerse = verse.text

        findViewById<TextView>(R.id.tvVerseRefRecite)?.text = verse.reference
        findViewById<TextView>(R.id.tvVerseBodyRecite)?.text = verse.text
        tvStatus = findViewById(R.id.tvReciteStatus)
        tvTranscript = findViewById(R.id.tvLiveTranscript)

        findViewById<Button>(R.id.btnStartRecite)?.setOnClickListener {
            if (ContextCompat.checkSelfPermission(this, Manifest.permission.RECORD_AUDIO) == PackageManager.PERMISSION_GRANTED) {
                tvStatus.text = "Listening... Speak the verse aloud clearly"
                engine.startListening(targetVerse, this)
            } else {
                ActivityCompat.requestPermissions(this, arrayOf(Manifest.permission.RECORD_AUDIO), 101)
            }
        }
    }

    override fun onPartialSpeech(text: String) {
        runOnUiThread { tvTranscript.text = text }
    }

    override fun onEvaluationComplete(accuracy: Float, passed: Boolean, missedWords: List<String>) {
        runOnUiThread {
            val pct = (accuracy * 100).toInt()
            if (passed) {
                prefs.isGateOpenToday = true
                db.recordRecitation("v1", accuracy, true)
                tvStatus.text = "Gate Opened! ($pct% match) ☀️ Apps unlocked for today!"
                Toast.makeText(this, "Scripture recited! Well done.", Toast.LENGTH_LONG).show()
                finish()
            } else {
                tvStatus.text = "Try again ($pct% match). Missed: ${missedWords.take(3).joinToString(", ")}"
            }
        }
    }

    override fun onError(error: String) {
        runOnUiThread { tvStatus.text = "Error: $error. Tap microphone to retry." }
    }

    override fun onDestroy() {
        super.onDestroy()
        engine.stop()
    }
}
