package com.habitlock.unlock.ui

import android.Manifest
import android.content.Context
import android.content.Intent
import android.content.pm.PackageManager
import android.os.Build
import android.os.Bundle
import android.os.VibrationEffect
import android.os.Vibrator
import android.util.Size
import android.widget.Button
import android.widget.ImageButton
import android.widget.ProgressBar
import android.widget.TextView
import android.widget.Toast
import androidx.appcompat.app.AppCompatActivity
import androidx.camera.core.CameraSelector
import androidx.camera.core.ExperimentalGetImage
import androidx.camera.core.ImageAnalysis
import androidx.camera.core.Preview
import androidx.camera.lifecycle.ProcessCameraProvider
import androidx.camera.view.PreviewView
import androidx.core.app.ActivityCompat
import androidx.core.content.ContextCompat
import com.google.mlkit.vision.common.InputImage
import com.google.mlkit.vision.pose.Pose
import com.habitlock.unlock.R
import com.habitlock.unlock.engine.PoseMissionDetector
import com.habitlock.unlock.engine.PoseOverlayView
import java.util.concurrent.Executors

@androidx.annotation.OptIn(ExperimentalGetImage::class)
class CameraPoseActivity : AppCompatActivity(), PoseMissionDetector.FormListener {

    private lateinit var previewView: PreviewView
    private lateinit var overlayView: PoseOverlayView
    private lateinit var tvRepCount: TextView
    private lateinit var tvFeedback: TextView
    private lateinit var pbProgress: ProgressBar
    private lateinit var detector: PoseMissionDetector
    private val cameraExecutor = Executors.newSingleThreadExecutor()

    private var isSquat = true
    private var targetReps = 20
    private var missionTitle = "Squats"
    private var rewardMinutes = 15

    companion object {
        private const val CAMERA_REQ_CODE = 101
    }

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_camera_pose)

        isSquat = intent.getBooleanExtra("IS_SQUAT", true)
        targetReps = intent.getIntExtra("TARGET_REPS", 20)
        missionTitle = intent.getStringExtra("MISSION_TITLE") ?: if (isSquat) "20 Squats" else "10 Push-ups"
        rewardMinutes = intent.getIntExtra("REWARD_MIN", 15)

        previewView = findViewById(R.id.cameraPreview)
        overlayView = findViewById(R.id.poseOverlay)
        tvRepCount = findViewById(R.id.tvRepCounter)
        tvFeedback = findViewById(R.id.tvFeedbackTip)
        pbProgress = findViewById(R.id.pbMissionProgress)

        findViewById<TextView>(R.id.tvActivityTitle)?.text = missionTitle
        findViewById<ImageButton>(R.id.btnCloseCamera)?.setOnClickListener { finish() }

        detector = PoseMissionDetector(this)
        detector.setMission(isSquat, targetReps)

        tvRepCount.text = "0 / $targetReps"
        pbProgress.max = targetReps
        pbProgress.progress = 0

        if (allPermissionsGranted()) {
            startCamera()
        } else {
            ActivityCompat.requestPermissions(
                this,
                arrayOf(Manifest.permission.CAMERA),
                CAMERA_REQ_CODE
            )
        }
    }

    private fun allPermissionsGranted() = ContextCompat.checkSelfPermission(
        this, Manifest.permission.CAMERA
    ) == PackageManager.PERMISSION_GRANTED

    override fun onRequestPermissionsResult(requestCode: Int, permissions: Array<out String>, grantResults: IntArray) {
        super.onRequestPermissionsResult(requestCode, permissions, grantResults)
        if (requestCode == CAMERA_REQ_CODE && allPermissionsGranted()) {
            startCamera()
        } else {
            Toast.makeText(this, "Camera permission needed to count reps on-device", Toast.LENGTH_LONG).show()
            finish()
        }
    }

    private fun startCamera() {
        val cameraProviderFuture = ProcessCameraProvider.getInstance(this)
        cameraProviderFuture.addListener({
            val cameraProvider = cameraProviderFuture.get()
            val preview = Preview.Builder().build().also {
                it.setSurfaceProvider(previewView.surfaceProvider)
            }

            val imageAnalysis = ImageAnalysis.Builder()
                .setTargetResolution(Size(480, 640))
                .setBackpressureStrategy(ImageAnalysis.STRATEGY_KEEP_ONLY_LATEST)
                .build()

            imageAnalysis.setAnalyzer(cameraExecutor) { imageProxy ->
                val mediaImage = imageProxy.image
                if (mediaImage != null) {
                    val rotationDegrees = imageProxy.imageInfo.rotationDegrees
                    val image = InputImage.fromMediaImage(mediaImage, rotationDegrees)
                    detector.processImage(image, this)
                }
                imageProxy.close()
            }

            val cameraSelector = CameraSelector.DEFAULT_FRONT_CAMERA
            try {
                cameraProvider.unbindAll()
                cameraProvider.bindToLifecycle(this, cameraSelector, preview, imageAnalysis)
            } catch (e: Exception) {
                e.printStackTrace()
            }
        }, ContextCompat.getMainExecutor(this))
    }

    override fun onRepCounted(currentReps: Int, targetReps: Int) {
        runOnUiThread {
            tvRepCount.text = "$currentReps / $targetReps"
            pbProgress.progress = currentReps
            triggerHaptic()
        }
    }

    override fun onFeedback(tip: String) {
        runOnUiThread {
            tvFeedback.text = tip
        }
    }

    override fun onPoseDetected(pose: Pose) {
        runOnUiThread {
            overlayView.setPose(pose, 480, 640)
        }
    }

    override fun onMissionComplete(rewardMinutes: Int) {
        runOnUiThread {
            val intent = Intent(this, MissionSuccessActivity::class.java).apply {
                putExtra("MISSION_TITLE", missionTitle)
                putExtra("REWARD_MINUTES", this@CameraPoseActivity.rewardMinutes)
                putExtra("REPS_OR_STEPS", targetReps)
            }
            startActivity(intent)
            finish()
        }
    }

    private fun triggerHaptic() {
        val vibrator = getSystemService(Context.VIBRATOR_SERVICE) as Vibrator
        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.O) {
            vibrator.vibrate(VibrationEffect.createOneShot(80, VibrationEffect.DEFAULT_AMPLITUDE))
        } else {
            vibrator.vibrate(80)
        }
    }

    override fun onDestroy() {
        super.onDestroy()
        cameraExecutor.shutdown()
        detector.close()
    }
}
