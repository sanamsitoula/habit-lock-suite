package com.habitlock.sunlight.engine

import android.content.Context
import android.graphics.Bitmap
import com.google.mlkit.vision.common.InputImage
import com.google.mlkit.vision.label.ImageLabeling
import com.google.mlkit.vision.label.defaults.ImageLabelerOptions

class SkyClassifierEngine(context: Context) {
    private val labeler = ImageLabeling.getClient(ImageLabelerOptions.DEFAULT_OPTIONS)

    interface SkyCallback {
        fun onClassified(isSkyOrOutdoor: Boolean, confidence: Float, detectedLabels: List<String>)
    }

    fun classifyBitmap(bitmap: Bitmap, callback: SkyCallback) {
        val image = InputImage.fromBitmap(bitmap, 0)
        labeler.process(image)
            .addOnSuccessListener { labels ->
                val names = labels.map { it.text.lowercase() }
                val hasSky = names.any { it.contains("sky") || it.contains("cloud") || it.contains("sun") || it.contains("outdoor") || it.contains("daytime") }
                val conf = labels.firstOrNull()?.confidence ?: 0.5f
                callback.onClassified(hasSky, conf, names)
            }
            .addOnFailureListener {
                callback.onClassified(false, 0f, emptyList())
            }
    }
}
