package com.habitlock.versegate.engine

import android.content.Context
import android.content.Intent
import android.os.Bundle
import android.speech.RecognitionListener
import android.speech.RecognizerIntent
import android.speech.SpeechRecognizer
import java.util.Locale
import kotlin.math.max

class SpeechRecognitionEngine(private val context: Context) {

    interface ReciteListener {
        fun onPartialSpeech(text: String)
        fun onEvaluationComplete(accuracy: Float, passed: Boolean, missedWords: List<String>)
        fun onError(error: String)
    }

    private var speechRecognizer: SpeechRecognizer? = null

    fun startListening(targetVerseText: String, listener: ReciteListener) {
        if (!SpeechRecognizer.isRecognitionAvailable(context)) {
            listener.onError("Speech recognition not available on device")
            return
        }

        speechRecognizer = SpeechRecognizer.createSpeechRecognizer(context).apply {
            setRecognitionListener(object : RecognitionListener {
                override fun onReadyForSpeech(params: Bundle?) {}
                override fun onBeginningOfSpeech() {}
                override fun onRmsChanged(rmsdB: Float) {}
                override fun onBufferReceived(buffer: ByteArray?) {}
                override fun onEndOfSpeech() {}
                override fun onError(error: Int) {
                    listener.onError("Speech error code: $error")
                }
                override fun onResults(results: Bundle?) {
                    val matches = results?.getStringArrayList(SpeechRecognizer.RESULTS_RECOGNITION)
                    val spoken = matches?.firstOrNull() ?: ""
                    evaluateRecitation(spoken, targetVerseText, listener)
                }
                override fun onPartialResults(partialResults: Bundle?) {
                    val partial = partialResults?.getStringArrayList(SpeechRecognizer.RESULTS_RECOGNITION)?.firstOrNull() ?: ""
                    listener.onPartialSpeech(partial)
                }
                override fun onEvent(eventType: Int, params: Bundle?) {}
            })
        }

        val intent = Intent(RecognizerIntent.ACTION_RECOGNIZE_SPEECH).apply {
            putExtra(RecognizerIntent.EXTRA_LANGUAGE_MODEL, RecognizerIntent.LANGUAGE_MODEL_FREE_FORM)
            putExtra(RecognizerIntent.EXTRA_LANGUAGE, Locale.getDefault())
            putExtra(RecognizerIntent.EXTRA_PARTIAL_RESULTS, true)
        }
        speechRecognizer?.startListening(intent)
    }

    fun stop() {
        speechRecognizer?.stopListening()
        speechRecognizer?.destroy()
    }

    fun evaluateRecitation(spoken: String, target: String, listener: ReciteListener) {
        val cleanSpoken = spoken.lowercase().replace(Regex("[^a-z0-9\\s]"), "").split("\\s+".toRegex())
        val cleanTarget = target.lowercase().replace(Regex("[^a-z0-9\\s]"), "").split("\\s+".toRegex())

        var matches = 0
        val missed = mutableListOf<String>()

        for (word in cleanTarget) {
            if (cleanSpoken.contains(word)) {
                matches++
            } else {
                missed.add(word)
            }
        }

        val accuracy = if (cleanTarget.isNotEmpty()) matches.toFloat() / cleanTarget.size else 1f
        val passed = accuracy >= 0.85f // 85% accuracy required to open gate
        listener.onEvaluationComplete(accuracy, passed, missed)
    }
}
