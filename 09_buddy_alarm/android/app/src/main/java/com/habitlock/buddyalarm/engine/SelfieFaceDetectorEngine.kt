package com.habitlock.buddyalarm.engine
import android.graphics.Bitmap
import com.google.mlkit.vision.common.InputImage
import com.google.mlkit.vision.face.FaceDetection
import com.google.mlkit.vision.face.FaceDetectorOptions
class SelfieFaceDetectorEngine {
    private val detector = FaceDetection.getClient(
        FaceDetectorOptions.Builder()
            .setClassificationMode(FaceDetectorOptions.CLASSIFICATION_MODE_ALL)
            .build()
    )
    fun verifyWakeSelfie(bitmap: Bitmap, onResult: (Boolean) -> Unit) {
        detector.process(InputImage.fromBitmap(bitmap, 0))
            .addOnSuccessListener { faces ->
                val valid = faces.any { (it.leftEyeOpenProbability ?: 0f) > 0.5f && (it.rightEyeOpenProbability ?: 0f) > 0.5f }
                onResult(valid)
            }
            .addOnFailureListener { onResult(false) }
    }
}
