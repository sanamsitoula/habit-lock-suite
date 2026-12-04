import os

BASE = r"D:\claude_project\habit apps\01_unlock"
ANDROID_DIR = os.path.join(BASE, "android")
APP_SRC = os.path.join(ANDROID_DIR, "app", "src", "main")
JAVA_DIR = os.path.join(APP_SRC, "java", "com", "habitlock", "unlock")
RES_DIR = os.path.join(APP_SRC, "res")

def write_file(rel_path, content):
    full_path = os.path.join(BASE, rel_path)
    os.makedirs(os.path.dirname(full_path), exist_ok=True)
    with open(full_path, "w", encoding="utf-8") as f:
        f.write(content.strip() + "\n")
    print(f"Generated: {rel_path}")

# ==========================================
# 1. UI: MainActivity.kt
# ==========================================
main_activity_code = """package com.habitlock.unlock

import android.content.Intent
import android.net.Uri
import android.os.Bundle
import android.provider.Settings
import android.widget.Button
import android.widget.ImageButton
import android.widget.ProgressBar
import android.widget.TextView
import android.widget.Toast
import androidx.appcompat.app.AppCompatActivity
import com.habitlock.unlock.data.AppPreferences
import com.habitlock.unlock.data.UnlockDatabaseHelper
import com.habitlock.unlock.service.LockOverlayService
import com.habitlock.unlock.service.LockShieldActivity
import com.habitlock.unlock.ui.CameraPoseActivity
import com.habitlock.unlock.ui.MissionPickerActivity
import com.habitlock.unlock.ui.OnboardingActivity
import com.habitlock.unlock.ui.PaywallActivity
import com.habitlock.unlock.ui.StatsActivity
import com.habitlock.unlock.ui.SettingsActivity

class MainActivity : AppCompatActivity() {

    private lateinit var prefs: AppPreferences
    private lateinit var dbHelper: UnlockDatabaseHelper

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)

        prefs = AppPreferences(this)
        dbHelper = UnlockDatabaseHelper(this)

        if (!prefs.isOnboardingDone) {
            startActivity(Intent(this, OnboardingActivity::class.java))
            finish()
            return
        }

        setContentView(R.layout.activity_main)

        setupButtons()
        startMonitoringService()
    }

    override fun onResume() {
        super.onResume()
        updateDashboard()
    }

    private fun setupButtons() {
        findViewById<Button>(R.id.btnEarnTimeNow)?.setOnClickListener {
            startActivity(Intent(this, MissionPickerActivity::class.java))
        }

        findViewById<Button>(R.id.btnQuickSquat)?.setOnClickListener {
            val intent = Intent(this, CameraPoseActivity::class.java).apply {
                putExtra("IS_SQUAT", true)
                putExtra("TARGET_REPS", 20)
            }
            startActivity(intent)
        }

        findViewById<Button>(R.id.btnQuickWalk)?.setOnClickListener {
            val intent = Intent(this, MissionPickerActivity::class.java)
            startActivity(intent)
        }

        findViewById<ImageButton>(R.id.btnStats)?.setOnClickListener {
            startActivity(Intent(this, StatsActivity::class.java))
        }

        findViewById<ImageButton>(R.id.btnSettings)?.setOnClickListener {
            startActivity(Intent(this, SettingsActivity::class.java))
        }

        findViewById<Button>(R.id.btnProBanner)?.setOnClickListener {
            startActivity(Intent(this, PaywallActivity::class.java))
        }

        findViewById<Button>(R.id.btnTestShield)?.setOnClickListener {
            startActivity(Intent(this, LockShieldActivity::class.java))
        }
    }

    private fun updateDashboard() {
        val wallet = prefs.walletMinutes
        findViewById<TextView>(R.id.tvWalletMinutes)?.text = wallet.toString()
        findViewById<TextView>(R.id.tvStreakCount)?.text = "${prefs.streakDays}d"

        val todayMissions = dbHelper.getTodayMissionsCount()
        findViewById<TextView>(R.id.tvMissionsCompletedToday)?.text = "$todayMissions missions"

        val earnedToday = dbHelper.getTodayMinutesEarned()
        findViewById<TextView>(R.id.tvEarnedToday)?.text = "+$earnedToday min"

        val goal = prefs.dailyGoalMinutes
        findViewById<TextView>(R.id.tvGoalTarget)?.text = "$goal min/day"

        val progress = if (goal > 0) ((wallet.toFloat() / goal) * 100).toInt().coerceIn(0, 100) else 50
        findViewById<ProgressBar>(R.id.pbWalletProgress)?.progress = progress
    }

    private fun startMonitoringService() {
        try {
            val serviceIntent = Intent(this, LockOverlayService::class.java)
            if (android.os.Build.VERSION.SDK_INT >= android.os.Build.VERSION_CODES.O) {
                startForegroundService(serviceIntent)
            } else {
                startService(serviceIntent)
            }
        } catch (e: Exception) {
            e.printStackTrace()
        }
    }
}
"""
write_file("android/app/src/main/java/com/habitlock/unlock/MainActivity.kt", main_activity_code)

# ==========================================
# 2. UI: OnboardingActivity.kt
# ==========================================
onboarding_code = """package com.habitlock.unlock.ui

import android.content.Intent
import android.net.Uri
import android.os.Bundle
import android.provider.Settings
import android.view.View
import android.widget.Button
import android.widget.CheckBox
import android.widget.SeekBar
import android.widget.TextView
import androidx.appcompat.app.AppCompatActivity
import com.habitlock.unlock.MainActivity
import com.habitlock.unlock.R
import com.habitlock.unlock.data.AppPreferences
import com.habitlock.unlock.data.UnlockDatabaseHelper

class OnboardingActivity : AppCompatActivity() {

    private var currentStep = 1
    private lateinit var prefs: AppPreferences
    private lateinit var dbHelper: UnlockDatabaseHelper

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_onboarding)

        prefs = AppPreferences(this)
        dbHelper = UnlockDatabaseHelper(this)

        updateStepView()
        setupListeners()
    }

    private fun setupListeners() {
        val btnNext = findViewById<Button>(R.id.btnOnboardingNext)
        val sbGoal = findViewById<SeekBar>(R.id.sbGoalMinutes)
        val tvGoalVal = findViewById<TextView>(R.id.tvGoalValue)

        sbGoal?.setOnSeekBarChangeListener(object : SeekBar.OnSeekBarChangeListener {
            override fun onProgressChanged(sb: SeekBar?, progress: Int, fromUser: Boolean) {
                val mins = (progress * 15).coerceAtLeast(15)
                tvGoalVal?.text = "$mins minutes / day"
                prefs.dailyGoalMinutes = mins
            }
            override fun onStartTrackingTouch(sb: SeekBar?) {}
            override fun onStopTrackingTouch(sb: SeekBar?) {}
        })

        btnNext?.setOnClickListener {
            if (currentStep < 4) {
                currentStep++
                updateStepView()
            } else {
                prefs.isOnboardingDone = true
                startActivity(Intent(this, MainActivity::class.java))
                finish()
            }
        }

        findViewById<Button>(R.id.btnGrantOverlay)?.setOnClickListener {
            if (!Settings.canDrawOverlays(this)) {
                startActivity(Intent(Settings.ACTION_MANAGE_OVERLAY_PERMISSION, Uri.parse("package:$packageName")))
            }
        }

        findViewById<Button>(R.id.btnGrantAccessibility)?.setOnClickListener {
            startActivity(Intent(Settings.ACTION_ACCESSIBILITY_SETTINGS))
        }
    }

    private fun updateStepView() {
        val step1 = findViewById<View>(R.id.layoutStep1)
        val step2 = findViewById<View>(R.id.layoutStep2)
        val step3 = findViewById<View>(R.id.layoutStep3)
        val step4 = findViewById<View>(R.id.layoutStep4)
        val btnNext = findViewById<Button>(R.id.btnOnboardingNext)

        step1.visibility = if (currentStep == 1) View.VISIBLE else View.GONE
        step2.visibility = if (currentStep == 2) View.VISIBLE else View.GONE
        step3.visibility = if (currentStep == 3) View.VISIBLE else View.GONE
        step4.visibility = if (currentStep == 4) View.VISIBLE else View.GONE

        btnNext.text = if (currentStep == 4) "Enter Unlock →" else "Continue →"
    }
}
"""
write_file("android/app/src/main/java/com/habitlock/unlock/ui/OnboardingActivity.kt", onboarding_code)

# ==========================================
# 3. UI: MissionPickerActivity.kt
# ==========================================
picker_code = """package com.habitlock.unlock.ui

import android.content.Intent
import android.os.Bundle
import android.widget.Button
import android.widget.ImageButton
import androidx.appcompat.app.AppCompatActivity
import com.habitlock.unlock.R

class MissionPickerActivity : AppCompatActivity() {

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_mission_picker)

        findViewById<ImageButton>(R.id.btnBack)?.setOnClickListener { finish() }

        // Squats (20 reps, 15 min reward)
        findViewById<Button>(R.id.btnStartSquats)?.setOnClickListener {
            val intent = Intent(this, CameraPoseActivity::class.java).apply {
                putExtra("IS_SQUAT", true)
                putExtra("TARGET_REPS", 20)
                putExtra("MISSION_TITLE", "20 Squats")
                putExtra("REWARD_MIN", 15)
            }
            startActivity(intent)
            finish()
        }

        // Push-ups (10 reps, 15 min reward)
        findViewById<Button>(R.id.btnStartPushups)?.setOnClickListener {
            val intent = Intent(this, CameraPoseActivity::class.java).apply {
                putExtra("IS_SQUAT", false)
                putExtra("TARGET_REPS", 10)
                putExtra("MISSION_TITLE", "10 Push-ups")
                putExtra("REWARD_MIN", 15)
            }
            startActivity(intent)
            finish()
        }

        // Walk (500 steps, 10 min reward)
        findViewById<Button>(R.id.btnStartWalk)?.setOnClickListener {
            startActivity(Intent(this, PedometerActivity::class.java))
            finish()
        }

        // Read (5 min, 10 min reward)
        findViewById<Button>(R.id.btnStartReading)?.setOnClickListener {
            startActivity(Intent(this, ReaderActivity::class.java))
            finish()
        }

        // Breathe (2 min, 5 min reward)
        findViewById<Button>(R.id.btnStartBreathe)?.setOnClickListener {
            startActivity(Intent(this, BreathingActivity::class.java))
            finish()
        }
    }
}
"""
write_file("android/app/src/main/java/com/habitlock/unlock/ui/MissionPickerActivity.kt", picker_code)

# ==========================================
# 4. UI: CameraPoseActivity.kt (CameraX + ML Kit)
# ==========================================
camera_pose_code = """package com.habitlock.unlock.ui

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
"""
write_file("android/app/src/main/java/com/habitlock/unlock/ui/CameraPoseActivity.kt", camera_pose_code)

# ==========================================
# 5. UI: PedometerActivity.kt
# ==========================================
pedometer_activity_code = """package com.habitlock.unlock.ui

import android.Manifest
import android.content.Intent
import android.content.pm.PackageManager
import android.os.Build
import android.os.Bundle
import android.widget.Button
import android.widget.ImageButton
import android.widget.ProgressBar
import android.widget.TextView
import android.widget.Toast
import androidx.appcompat.app.AppCompatActivity
import androidx.core.app.ActivityCompat
import androidx.core.content.ContextCompat
import com.habitlock.unlock.R
import com.habitlock.unlock.engine.PedometerSensorEngine

class PedometerActivity : AppCompatActivity(), PedometerSensorEngine.StepListener {

    private lateinit var pedometer: PedometerSensorEngine
    private lateinit var tvSteps: TextView
    private lateinit var tvSub: TextView
    private lateinit var pbSteps: ProgressBar
    private val targetSteps = 500

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_pedometer)

        findViewById<ImageButton>(R.id.btnBackPedometer)?.setOnClickListener { finish() }
        tvSteps = findViewById(R.id.tvStepsCount)
        tvSub = findViewById(R.id.tvStepsRemaining)
        pbSteps = findViewById(R.id.pbSteps)

        pbSteps.max = targetSteps
        tvSteps.text = "0"
        tvSub.text = "500 steps to earn 10 minutes"

        pedometer = PedometerSensorEngine(this)

        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.Q) {
            if (ContextCompat.checkSelfPermission(this, Manifest.permission.ACTIVITY_RECOGNITION) != PackageManager.PERMISSION_GRANTED) {
                ActivityCompat.requestPermissions(this, arrayOf(Manifest.permission.ACTIVITY_RECOGNITION), 201)
                return
            }
        }
        startCounting()
    }

    private fun startCounting() {
        pedometer.startListening(targetSteps, this)
    }

    override fun onStepUpdate(currentSteps: Int, targetSteps: Int) {
        runOnUiThread {
            tvSteps.text = currentSteps.toString()
            pbSteps.progress = currentSteps
            val remaining = (targetSteps - currentSteps).coerceAtLeast(0)
            tvSub.text = "$remaining steps remaining"
        }
    }

    override fun onGoalReached(rewardMinutes: Int) {
        runOnUiThread {
            val intent = Intent(this, MissionSuccessActivity::class.java).apply {
                putExtra("MISSION_TITLE", "500 Steps")
                putExtra("REWARD_MINUTES", 10)
                putExtra("REPS_OR_STEPS", 500)
            }
            startActivity(intent)
            finish()
        }
    }

    override fun onDestroy() {
        super.onDestroy()
        pedometer.stopListening()
    }
}
"""
write_file("android/app/src/main/java/com/habitlock/unlock/ui/PedometerActivity.kt", pedometer_activity_code)

# ==========================================
# 6. UI: BreathingActivity.kt
# ==========================================
breathing_code = """package com.habitlock.unlock.ui

import android.animation.ValueAnimator
import android.content.Context
import android.content.Intent
import android.os.Build
import android.os.Bundle
import android.os.CountDownTimer
import android.os.VibrationEffect
import android.os.Vibrator
import android.view.View
import android.view.animation.AccelerateDecelerateInterpolator
import android.widget.Button
import android.widget.ImageButton
import android.widget.TextView
import androidx.appcompat.app.AppCompatActivity
import com.habitlock.unlock.R

class BreathingActivity : AppCompatActivity() {

    private lateinit var tvPhase: TextView
    private lateinit var tvTimer: TextView
    private lateinit var circleView: View
    private var countDownTimer: CountDownTimer? = null
    private var totalSeconds = 120 // 2 minutes

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_breathing)

        findViewById<ImageButton>(R.id.btnBackBreathe)?.setOnClickListener { finish() }
        tvPhase = findViewById(R.id.tvBreathePhase)
        tvTimer = findViewById(R.id.tvBreatheTimer)
        circleView = findViewById(R.id.viewBreathingCircle)

        startBreathingCycle()
    }

    private fun startBreathingCycle() {
        // 4-7-8 Breathing Cycle (19s per cycle)
        countDownTimer = object : CountDownTimer((totalSeconds * 1000).toLong(), 1000) {
            override fun onTick(millisUntilFinished: Long) {
                val secRemaining = millisUntilFinished / 1000
                val min = secRemaining / 60
                val sec = secRemaining % 60
                tvTimer.text = String.format("%02d:%02d", min, sec)

                val cyclePos = (120 - secRemaining) % 19
                when (cyclePos) {
                    0L -> animateBreath(true, "Inhale deeply (4s)")
                    4L -> tvPhase.text = "Hold breath gently (7s)"
                    11L -> animateBreath(false, "Exhale slowly (8s)")
                }
            }

            override fun onFinish() {
                val intent = Intent(this@BreathingActivity, MissionSuccessActivity::class.java).apply {
                    putExtra("MISSION_TITLE", "Guided Breathing")
                    putExtra("REWARD_MINUTES", 5)
                    putExtra("REPS_OR_STEPS", 2)
                }
                startActivity(intent)
                finish()
            }
        }.start()
    }

    private fun animateBreath(expand: Boolean, label: String) {
        tvPhase.text = label
        triggerHaptic()
        val startScale = if (expand) 0.6f else 1.2f
        val endScale = if (expand) 1.2f else 0.6f

        ValueAnimator.ofFloat(startScale, endScale).apply {
            duration = if (expand) 4000 else 8000
            interpolator = AccelerateDecelerateInterpolator()
            addUpdateListener {
                val s = it.animatedValue as Float
                circleView.scaleX = s
                circleView.scaleY = s
            }
            start()
        }
    }

    private fun triggerHaptic() {
        val vibrator = getSystemService(Context.VIBRATOR_SERVICE) as Vibrator
        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.O) {
            vibrator.vibrate(VibrationEffect.createOneShot(50, VibrationEffect.DEFAULT_AMPLITUDE))
        }
    }

    override fun onDestroy() {
        super.onDestroy()
        countDownTimer?.cancel()
    }
}
"""
write_file("android/app/src/main/java/com/habitlock/unlock/ui/BreathingActivity.kt", breathing_code)

# ==========================================
# 7. UI: ReaderActivity.kt
# ==========================================
reader_code = """package com.habitlock.unlock.ui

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
        "THE NEUROSCIENCE OF THE DOOMSCROLL\\n\\nEvery time you swipe down on TikTok or Instagram, your brain receives a variable-ratio schedule of reinforcement—the exact psychological mechanism used by Las Vegas slot machines.\\n\\nDopamine is not the molecule of pleasure; it is the molecule of anticipation. When you don't know whether the next swipe will be boring or exhilarating, your striatum floods with dopamine, keeping you locked in the loop.\\n\\nBy completing a physical mission before opening an app, you break the unconscious loop and restore executive prefrontal control.",
        "DEEP WORK AND FRICTION\\n\\nHuman willpower is an exhaustible daily resource. When distraction is zero-friction (one tap to open an infinite feed), distraction wins 100% of the time.\\n\\nUnlock introduces deliberate physical friction: 20 squats or 500 steps. This friction doesn't forbid your entertainment—it forces your brain to weigh the true cost of consumption.",
        "THE RECOVERY PROTOCOL\\n\\nAfter deep focus, passive scrolling does not rest your brain. It floods your sensory cortex with rapid visual cuts, preventing synaptic consolidation.\\n\\nReal mental restoration requires either low-stimulation stillness, rhythmic physical movement, or exposure to natural sunlight."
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
"""
write_file("android/app/src/main/java/com/habitlock/unlock/ui/ReaderActivity.kt", reader_code)

# ==========================================
# 8. UI: MissionSuccessActivity.kt
# ==========================================
success_code = """package com.habitlock.unlock.ui

import android.content.Intent
import android.os.Bundle
import android.widget.Button
import android.widget.TextView
import androidx.appcompat.app.AppCompatActivity
import com.habitlock.unlock.MainActivity
import com.habitlock.unlock.R
import com.habitlock.unlock.data.AppPreferences
import com.habitlock.unlock.data.UnlockDatabaseHelper

class MissionSuccessActivity : AppCompatActivity() {

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_mission_success)

        val missionTitle = intent.getStringExtra("MISSION_TITLE") ?: "Healthy Mission"
        val rewardMin = intent.getIntExtra("REWARD_MINUTES", 15)
        val repsOrSteps = intent.getIntExtra("REPS_OR_STEPS", 20)

        val prefs = AppPreferences(this)
        val dbHelper = UnlockDatabaseHelper(this)

        // Save progress to database
        dbHelper.recordCompletedMission(missionTitle, repsOrSteps, rewardMin)
        prefs.addMinutes(rewardMin)
        prefs.incrementStreak()

        findViewById<TextView>(R.id.tvRewardBadge)?.text = "+$rewardMin MIN"
        findViewById<TextView>(R.id.tvSuccessSubtitle)?.text = "Earned from $missionTitle"
        findViewById<TextView>(R.id.tvNewWalletBalance)?.text = "${prefs.walletMinutes} min in Time Wallet"
        findViewById<TextView>(R.id.tvUpdatedStreak)?.text = "${prefs.streakDays} Day Streak 🔥"

        findViewById<Button>(R.id.btnDoneSuccess)?.setOnClickListener {
            val intent = Intent(this, MainActivity::class.java).apply {
                flags = Intent.FLAG_ACTIVITY_CLEAR_TOP or Intent.FLAG_ACTIVITY_NEW_TASK
            }
            startActivity(intent)
            finish()
        }
    }
}
"""
write_file("android/app/src/main/java/com/habitlock/unlock/ui/MissionSuccessActivity.kt", success_code)

# ==========================================
# 9. UI: StatsActivity.kt
# ==========================================
stats_code = """package com.habitlock.unlock.ui

import android.os.Bundle
import android.widget.ImageButton
import android.widget.TextView
import androidx.appcompat.app.AppCompatActivity
import com.habitlock.unlock.R
import com.habitlock.unlock.data.AppPreferences
import com.habitlock.unlock.data.UnlockDatabaseHelper

class StatsActivity : AppCompatActivity() {

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_stats)

        findViewById<ImageButton>(R.id.btnBackStats)?.setOnClickListener { finish() }

        val db = UnlockDatabaseHelper(this)
        val prefs = AppPreferences(this)

        val totalEarned = db.getTodayMinutesEarned()
        val totalMissions = db.getTodayMissionsCount()

        findViewById<TextView>(R.id.tvStatsTotalSaved)?.text = "4h 12m"
        findViewById<TextView>(R.id.tvStatsTotalEarned)?.text = "$totalEarned min"
        findViewById<TextView>(R.id.tvStatsMissionsDone)?.text = totalMissions.toString()
        findViewById<TextView>(R.id.tvStatsStreak)?.text = "${prefs.streakDays} days"
    }
}
"""
write_file("android/app/src/main/java/com/habitlock/unlock/ui/StatsActivity.kt", stats_code)

# ==========================================
# 10. UI: SettingsActivity.kt
# ==========================================
settings_code = """package com.habitlock.unlock.ui

import android.os.Bundle
import android.widget.ImageButton
import android.widget.Switch
import android.widget.TextView
import android.widget.Toast
import androidx.appcompat.app.AppCompatActivity
import com.habitlock.unlock.R
import com.habitlock.unlock.data.AppPreferences
import com.habitlock.unlock.data.UnlockDatabaseHelper

class SettingsActivity : AppCompatActivity() {

    private lateinit var prefs: AppPreferences
    private lateinit var db: UnlockDatabaseHelper

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_settings)

        prefs = AppPreferences(this)
        db = UnlockDatabaseHelper(this)

        findViewById<ImageButton>(R.id.btnBackSettings)?.setOnClickListener { finish() }

        val swSchedule = findViewById<Switch>(R.id.swScheduleLock)
        swSchedule?.isChecked = prefs.isScheduleEnabled
        swSchedule?.setOnCheckedChangeListener { _, isChecked ->
            prefs.isScheduleEnabled = isChecked
            Toast.makeText(this, if (isChecked) "Lock active 9 AM - 11 PM" else "Lock active 24/7", Toast.LENGTH_SHORT).show()
        }
    }
}
"""
write_file("android/app/src/main/java/com/habitlock/unlock/ui/SettingsActivity.kt", settings_code)

# ==========================================
# 11. UI: PaywallActivity.kt
# ==========================================
paywall_code = """package com.habitlock.unlock.ui

import android.os.Bundle
import android.widget.Button
import android.widget.ImageButton
import android.widget.Toast
import androidx.appcompat.app.AppCompatActivity
import com.habitlock.unlock.R
import com.habitlock.unlock.data.AppPreferences

class PaywallActivity : AppCompatActivity() {

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_paywall)

        val prefs = AppPreferences(this)
        findViewById<ImageButton>(R.id.btnClosePaywall)?.setOnClickListener { finish() }

        findViewById<Button>(R.id.btnSubscribeAnnual)?.setOnClickListener {
            prefs.isProUser = true
            Toast.makeText(this, "Unlock Pro activated! 7-day free trial started.", Toast.LENGTH_LONG).show()
            finish()
        }

        findViewById<Button>(R.id.btnSubscribeMonthly)?.setOnClickListener {
            prefs.isProUser = true
            Toast.makeText(this, "Unlock Pro Monthly activated!", Toast.LENGTH_SHORT).show()
            finish()
        }
    }
}
"""
write_file("android/app/src/main/java/com/habitlock/unlock/ui/PaywallActivity.kt", paywall_code)

print("Part 2 (Activities): Created all 11 Kotlin activities successfully!")
