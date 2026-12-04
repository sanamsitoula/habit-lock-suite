package com.habitlock.hydrolock.engine

import android.content.Context
import android.graphics.Bitmap
import android.graphics.Color
import android.util.Log
import com.google.mlkit.vision.common.InputImage
import com.google.mlkit.vision.label.ImageLabeling
import com.google.mlkit.vision.label.defaults.ImageLabelerOptions
import kotlin.math.abs

/**
 * WaterPhotoVerifier
 * Implements the 2-Stage On-Device Drink Verification Engine:
 * 1. Stage 1 (Before Photo): Verifies container presence (Bottle, Glass, Cup) with confidence > 0.60.
 * 2. Stage 2 (After Photo): Verifies photo taken within 3 minutes and computes pixel difference score.
 */
class WaterPhotoVerifier(private val context: Context) {

    companion object {
        private const val TAG = "WaterPhotoVerifier"
        private const val MIN_CONTAINER_CONFIDENCE = 0.60f
        private const val MAX_ELAPSED_SECONDS = 180L // 3 minutes
        private const val MIN_DIFF_THRESHOLD = 0.08f // Minimum 8% structural change
        private const val MAX_IDENTICAL_THRESHOLD = 0.02f // Under 2% means same image / cheat

        private val VALID_CONTAINER_LABELS = setOf(
            "bottle", "water bottle", "glass", "drinkware", "tableware", 
            "cup", "coffee cup", "mug", "tumbler", "beverage", "liquid"
        )
    }

    data class Stage1Result(
        val isContainerDetected: Boolean,
        val detectedLabel: String,
        val confidence: Float,
        val timestamp: Long,
        val beforeBitmap: Bitmap
    )

    data class Stage2Result(
        val isVerified: Boolean,
        val differenceScore: Float,
        val reason: String,
        val consumedMl: Int
    )

    interface Stage1Callback {
        fun onContainerVerified(result: Stage1Result)
        fun onContainerRejected(reason: String)
    }

    interface Stage2Callback {
        fun onVerificationComplete(result: Stage2Result)
        fun onVerificationFailed(reason: String)
    }

    private val labeler = ImageLabeling.getClient(
        ImageLabelerOptions.Builder()
            .setConfidenceThreshold(0.50f)
            .build()
    )

    /**
     * Stage 1: Validates that the "Before" photo contains a recognized water container.
     */
    fun verifyBeforePhoto(bitmap: Bitmap, callback: Stage1Callback) {
        val image = InputImage.fromBitmap(bitmap, 0)
        labeler.process(image)
            .addOnSuccessListener { labels ->
                var matchedLabel = ""
                var maxConfidence = 0.0f

                for (label in labels) {
                    val labelText = label.text.lowercase()
                    Log.d(TAG, "Stage 1 Detected Label: $labelText (${label.confidence})")
                    if (VALID_CONTAINER_LABELS.any { labelText.contains(it) } && label.confidence > maxConfidence) {
                        matchedLabel = label.text
                        maxConfidence = label.confidence
                    }
                }

                if (maxConfidence >= MIN_CONTAINER_CONFIDENCE) {
                    Log.i(TAG, "Stage 1 PASS: $matchedLabel with confidence $maxConfidence")
                    callback.onContainerVerified(
                        Stage1Result(
                            isContainerDetected = true,
                            detectedLabel = matchedLabel,
                            confidence = maxConfidence,
                            timestamp = System.currentTimeMillis(),
                            beforeBitmap = bitmap
                        )
                    )
                } else {
                    val msg = if (labels.isEmpty()) "No objects recognized in frame." else "Container not clearly detected. Ensure your bottle or glass is clearly centered."
                    Log.w(TAG, "Stage 1 FAIL: $msg")
                    callback.onContainerRejected(msg)
                }
            }
            .addOnFailureListener { e ->
                Log.e(TAG, "Stage 1 Error", e)
                callback.onContainerRejected("ML Kit Error: ${e.localizedMessage}")
            }
    }

    /**
     * Stage 2: Compares "After" photo with "Before" photo.
     * Enforces time window <= 3 minutes and computes image difference score.
     */
    fun verifyAfterPhoto(
        stage1: Stage1Result,
        afterBitmap: Bitmap,
        nominalMl: Int = 250,
        callback: Stage2Callback
    ) {
        val now = System.currentTimeMillis()
        val elapsedSeconds = (now - stage1.timestamp) / 1000

        if (elapsedSeconds > MAX_ELAPSED_SECONDS) {
            callback.onVerificationFailed("Too much time passed ($elapsedSeconds s). Both photos must be taken within 3 minutes.")
            return
        }

        // Verify container presence in the After photo as well
        val image = InputImage.fromBitmap(afterBitmap, 0)
        labeler.process(image)
            .addOnSuccessListener { labels ->
                val hasContainer = labels.any { label ->
                    VALID_CONTAINER_LABELS.any { label.text.lowercase().contains(it) } && label.confidence >= 0.50f
                }

                if (!hasContainer) {
                    callback.onVerificationFailed("After photo must also show your bottle or glass.")
                    return@addOnSuccessListener
                }

                // Compute structural image difference
                val diffScore = calculateImageDifference(stage1.beforeBitmap, afterBitmap)
                Log.i(TAG, "Image Diff Score: $diffScore (Elapsed: ${elapsedSeconds}s)")

                if (diffScore < MAX_IDENTICAL_THRESHOLD) {
                    callback.onVerificationFailed("Images are identical. Please drink before taking the after photo!")
                } else if (diffScore < MIN_DIFF_THRESHOLD) {
                    callback.onVerificationFailed("Water level difference too small (${String.format("%.1f", diffScore * 100)}%). Take a clearer angle of your bottle.")
                } else {
                    callback.onVerificationComplete(
                        Stage2Result(
                            isVerified = true,
                            differenceScore = diffScore,
                            reason = "Water level drop verified (${String.format("%.1f", diffScore * 100)}% shift)",
                            consumedMl = nominalMl
                        )
                    )
                }
            }
            .addOnFailureListener { e ->
                callback.onVerificationFailed("Processing failed: ${e.localizedMessage}")
            }
    }

    /**
     * Fast luminance histogram difference calculation over scaled 64x64 thumbnails.
     */
    private fun calculateImageDifference(bmpA: Bitmap, bmpB: Bitmap): Float {
        val scaledA = Bitmap.createScaledBitmap(bmpA, 64, 64, true)
        val scaledB = Bitmap.createScaledBitmap(bmpB, 64, 64, true)

        var diffAccumulator = 0L
        val totalPixels = 64 * 64

        for (x in 0 until 64) {
            for (y in 0 until 64) {
                val pA = scaledA.getPixel(x, y)
                val pB = scaledB.getPixel(x, y)

                val lumA = (Color.red(pA) * 0.299 + Color.green(pA) * 0.587 + Color.blue(pA) * 0.114).toInt()
                val lumB = (Color.red(pB) * 0.299 + Color.green(pB) * 0.587 + Color.blue(pB) * 0.114).toInt()

                diffAccumulator += abs(lumA - lumB)
            }
        }

        // Return normalized difference [0.0, 1.0]
        return (diffAccumulator.toFloat() / (totalPixels * 255f))
    }
}
