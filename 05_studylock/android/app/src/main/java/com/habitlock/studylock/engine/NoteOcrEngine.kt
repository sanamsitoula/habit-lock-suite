package com.habitlock.studylock.engine
import android.content.Context
import android.graphics.Bitmap
import com.google.mlkit.vision.common.InputImage
import com.google.mlkit.vision.text.TextRecognition
import com.google.mlkit.vision.text.latin.TextRecognizerOptions
class NoteOcrEngine(context: Context) {
    private val recognizer = TextRecognition.getClient(TextRecognizerOptions.DEFAULT_OPTIONS)
    interface OcrCallback { fun onExtracted(text: String); fun onError(e: String) }
    fun extractText(bitmap: Bitmap, callback: OcrCallback) {
        recognizer.process(InputImage.fromBitmap(bitmap, 0))
            .addOnSuccessListener { callback.onExtracted(it.text) }
            .addOnFailureListener { callback.onError(it.localizedMessage ?: "OCR failed") }
    }
}
