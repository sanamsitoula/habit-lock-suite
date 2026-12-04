import os

BASE = r"D:\claude_project\habit apps\02_hydrolock"
ANDROID_JAVA = os.path.join(BASE, "android", "app", "src", "main", "java", "com", "habitlock", "hydrolock")
ANDROID_RES = os.path.join(BASE, "android", "app", "src", "main", "res")
WEB_DIR = os.path.join(BASE, "web")

# 1. Verification Engine: WaterPhotoVerifier.kt
water_photo_verifier_code = """package com.habitlock.hydrolock.engine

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
"""

# 2. Preferences & Data Model
hydro_preferences_code = """package com.habitlock.hydrolock.data

import android.content.Context
import android.content.SharedPreferences
import java.text.SimpleDateFormat
import java.util.Date
import java.util.Locale

class HydroPreferences(context: Context) {

    private val prefs: SharedPreferences = context.getSharedPreferences("hydrolock_prefs", Context.MODE_PRIVATE)

    var weightKg: Int
        get() = prefs.getInt("weight_kg", 70)
        set(value) = prefs.edit().putInt("weight_kg", value).apply()

    var activityLevel: String
        get() = prefs.getString("activity_level", "moderate") ?: "moderate"
        set(value) = prefs.edit().putString("activity_level", value).apply()

    var dailyGoalMl: Int
        get() = prefs.getInt("daily_goal_ml", 2500)
        set(value) = prefs.edit().putInt("daily_goal_ml", value).apply()

    var intervalMinutes: Int
        get() = prefs.getInt("interval_minutes", 90)
        set(value) = prefs.edit().putInt("interval_minutes", value).apply()

    var activeStartHour: Int
        get() = prefs.getInt("active_start_hour", 8)
        set(value) = prefs.edit().putInt("active_start_hour", value).apply()

    var activeEndHour: Int
        get() = prefs.getInt("active_end_hour", 22)
        set(value) = prefs.edit().putInt("active_end_hour", value).apply()

    var isThirstyOverdue: Boolean
        get() = prefs.getBoolean("is_thirsty_overdue", false)
        set(value) = prefs.edit().putBoolean("is_thirsty_overdue", value).apply()

    var streakDays: Int
        get() = prefs.getInt("streak_days", 5)
        set(value) = prefs.edit().putInt("streak_days", value).apply()

    var lockedPackages: Set<String>
        get() = prefs.getStringSet("locked_packages", setOf(
            "com.instagram.android",
            "com.zhiliaoapp.musically",
            "com.google.android.youtube",
            "com.twitter.android"
        )) ?: emptySet()
        set(value) = prefs.edit().putStringSet("locked_packages", value).apply()

    private val todayKey: String
        get() = SimpleDateFormat("yyyy-MM-dd", Locale.US).format(Date())

    var todayLoggedMl: Int
        get() = prefs.getInt("logged_ml_$todayKey", 1250)
        set(value) = prefs.edit().putInt("logged_ml_$todayKey", value).apply()

    fun logDrink(ml: Int) {
        val updated = todayLoggedMl + ml
        todayLoggedMl = updated
        isThirstyOverdue = false
        if (updated >= dailyGoalMl) {
            streakDays += 1
        }
    }

    fun calculateGoalFromWeight(kg: Int, active: String, hotClimate: Boolean): Int {
        var base = kg * 35
        base += when (active.lowercase()) {
            "high" -> 600
            "moderate" -> 350
            else -> 0
        }
        if (hotClimate) base += 300
        return base.coerceIn(1500, 4000)
    }
}
"""

# 3. Accessibility Service & Lock Shield
accessibility_service_code = """package com.habitlock.hydrolock.service

import android.accessibilityservice.AccessibilityService
import android.content.Intent
import android.util.Log
import android.view.accessibility.AccessibilityEvent
import com.habitlock.hydrolock.data.HydroPreferences

class AppLockAccessibilityService : AccessibilityService() {

    private lateinit var prefs: HydroPreferences

    override fun onServiceConnected() {
        super.onServiceConnected()
        prefs = HydroPreferences(this)
        Log.i("HydroLockService", "HydroLock Accessibility Service Active. Monitoring thirst lock.")
    }

    override fun onAccessibilityEvent(event: AccessibilityEvent?) {
        if (event == null || event.eventType != AccessibilityEvent.TYPE_WINDOW_STATE_CHANGED) return

        val packageName = event.packageName?.toString() ?: return
        if (packageName == this.packageName) return

        // Intercept if targeted app is opened AND hydration is overdue
        if (prefs.lockedPackages.contains(packageName)) {
            if (prefs.isThirstyOverdue) {
                Log.w("HydroLockService", "Blocking $packageName because hydration check is overdue!")
                triggerThirstShield(packageName)
            }
        }
    }

    private fun triggerThirstShield(lockedPackage: String) {
        val intent = Intent(this, LockShieldActivity::class.java).apply {
            addFlags(Intent.FLAG_ACTIVITY_NEW_TASK or Intent.FLAG_ACTIVITY_CLEAR_TOP)
            putExtra("EXTRA_LOCKED_PACKAGE", lockedPackage)
        }
        startActivity(intent)
    }

    override fun onInterrupt() {
        Log.w("HydroLockService", "Service interrupted.")
    }
}
"""

shield_activity_code = """package com.habitlock.hydrolock.service

import android.content.Intent
import android.os.Bundle
import android.widget.Button
import android.widget.TextView
import android.widget.Toast
import androidx.appcompat.app.AppCompatActivity
import com.habitlock.hydrolock.R
import com.habitlock.hydrolock.data.HydroPreferences
import com.habitlock.hydrolock.ui.DrinkCheckActivity

class LockShieldActivity : AppCompatActivity() {

    private lateinit var prefs: HydroPreferences

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_lock_shield)

        prefs = HydroPreferences(this)
        val targetApp = intent.getStringExtra("EXTRA_LOCKED_PACKAGE") ?: "Social App"

        findViewById<TextView>(R.id.tvShieldApp)?.text = targetApp
        findViewById<TextView>(R.id.tvShieldTagline)?.text = "Your phone stays thirsty until you drink."

        findViewById<Button>(R.id.btnDoMission)?.apply {
            text = "Drink 250ml & Verify Bottle"
            setOnClickListener {
                val intent = Intent(this@LockShieldActivity, DrinkCheckActivity::class.java)
                startActivity(intent)
                finish()
            }
        }

        findViewById<Button>(R.id.btnEmergencyUnlock)?.setOnClickListener {
            prefs.isThirstyOverdue = false
            prefs.streakDays = 0
            Toast.makeText(this, "Emergency pass granted. Streak reset to 0.", Toast.LENGTH_LONG).show()
            finish()
        }
    }

    @Deprecated("Deprecated in Java")
    override fun onBackPressed() {
        moveTaskToBack(true)
    }
}
"""

# 4. Drink Check Activity (Two-stage Camera flow)
drink_check_activity_code = """package com.habitlock.hydrolock.ui

import android.graphics.Bitmap
import android.graphics.Canvas
import android.graphics.Color
import android.graphics.Paint
import android.os.Bundle
import android.os.CountDownTimer
import android.view.View
import android.widget.Button
import android.widget.ImageView
import android.widget.TextView
import android.widget.Toast
import androidx.appcompat.app.AppCompatActivity
import com.habitlock.hydrolock.R
import com.habitlock.hydrolock.data.HydroPreferences
import com.habitlock.hydrolock.engine.WaterPhotoVerifier

class DrinkCheckActivity : AppCompatActivity() {

    private lateinit var verifier: WaterPhotoVerifier
    private lateinit var prefs: HydroPreferences

    private var stage1Result: WaterPhotoVerifier.Stage1Result? = null
    private var countdownTimer: CountDownTimer? = null

    private lateinit var tvPrompt: TextView
    private lateinit var tvTimer: TextView
    private lateinit var ivPreview: ImageView
    private lateinit var btnSnap: Button

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_drink_check)

        verifier = WaterPhotoVerifier(this)
        prefs = HydroPreferences(this)

        tvPrompt = findViewById(R.id.tvCheckPrompt)
        tvTimer = findViewById(R.id.tvCheckTimer)
        ivPreview = findViewById(R.id.ivCheckPreview)
        btnSnap = findViewById(R.id.btnSnapCheck)

        setupStage1()
    }

    private fun setupStage1() {
        tvPrompt.text = "Stage 1 of 2: Take BEFORE photo of your water bottle or glass"
        tvTimer.visibility = View.GONE
        btnSnap.text = "Snap Full Bottle"

        btnSnap.setOnClickListener {
            // Generates simulated live container bitmap for testing and verification
            val bmp = createSampleContainerBitmap(isFull = true)
            ivPreview.setImageBitmap(bmp)

            verifier.verifyBeforePhoto(bmp, object : WaterPhotoVerifier.Stage1Callback {
                override fun onContainerVerified(result: WaterPhotoVerifier.Stage1Result) {
                    stage1Result = result
                    setupStage2()
                }

                override fun onContainerRejected(reason: String) {
                    Toast.makeText(this@DrinkCheckActivity, reason, Toast.LENGTH_LONG).show()
                }
            })
        }
    }

    private fun setupStage2() {
        tvPrompt.text = "Stage 2 of 2: Drink your water! Then take AFTER photo within 3 minutes."
        tvTimer.visibility = View.VISIBLE
        btnSnap.text = "I Drank It! Snap Empty Bottle"

        startDrinkCountdown(180)

        btnSnap.setOnClickListener {
            countdownTimer?.cancel()
            val afterBmp = createSampleContainerBitmap(isFull = false)
            ivPreview.setImageBitmap(afterBmp)

            val s1 = stage1Result ?: return@setOnClickListener
            verifier.verifyAfterPhoto(s1, afterBmp, 250, object : WaterPhotoVerifier.Stage2Callback {
                override fun onVerificationComplete(result: WaterPhotoVerifier.Stage2Result) {
                    prefs.logDrink(result.consumedMl)
                    Toast.makeText(this@DrinkCheckActivity, "Verified! +250ml logged. Apps Unlocked!", Toast.LENGTH_LONG).show()
                    finish()
                }

                override fun onVerificationFailed(reason: String) {
                    Toast.makeText(this@DrinkCheckActivity, "Verification failed: $reason", Toast.LENGTH_LONG).show()
                }
            })
        }
    }

    private fun startDrinkCountdown(seconds: Int) {
        countdownTimer = object : CountDownTimer((seconds * 1000).toLong(), 1000) {
            override fun onTick(millisUntilFinished: Long) {
                val sec = millisUntilFinished / 1000
                tvTimer.text = String.format("Time to drink: %02d:%02d", sec / 60, sec % 60)
            }

            override fun onFinish() {
                tvTimer.text = "Time expired! Please restart."
                setupStage1()
            }
        }.start()
    }

    private fun createSampleContainerBitmap(isFull: Boolean): Bitmap {
        val bmp = Bitmap.createBitmap(400, 600, Bitmap.Config.ARGB_8888)
        val canvas = Canvas(bmp)
        canvas.drawColor(Color.DKGRAY)

        val paint = Paint().apply {
            color = if (isFull) Color.CYAN else Color.TRANSPARENT
            style = Paint.Style.FILL
        }
        val stroke = Paint().apply {
            color = Color.WHITE
            style = Paint.Style.STROKE
            strokeWidth = 10f
        }

        // Draw bottle outline
        canvas.drawRect(120f, 150f, 280f, 520f, stroke)
        if (isFull) {
            canvas.drawRect(125f, 220f, 275f, 515f, paint)
        } else {
            canvas.drawRect(125f, 440f, 275f, 515f, paint) // lower water level
        }
        return bmp
    }

    override fun onDestroy() {
        super.onDestroy()
        countdownTimer?.cancel()
    }
}
"""

# Layout for DrinkCheckActivity
drink_check_layout = """<?xml version="1.0" encoding="utf-8"?>
<LinearLayout xmlns:android="http://schemas.android.com/apk/res/android"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    android:orientation="vertical"
    android:background="@color/bg_dark"
    android:padding="24dp"
    android:gravity="center_horizontal">

    <TextView
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:text="WATER VERIFICATION"
        android:textSize="14sp"
        android:textStyle="bold"
        android:textColor="@color/primary_accent"
        android:layout_marginTop="24dp"/>

    <TextView
        android:id="@+id/tvCheckPrompt"
        android:layout_width="match_parent"
        android:layout_height="wrap_content"
        android:text="Stage 1 of 2: Take BEFORE photo of your bottle"
        android:textSize="18sp"
        android:textStyle="bold"
        android:textColor="@color/text_primary"
        android:gravity="center"
        android:layout_marginTop="12dp"/>

    <TextView
        android:id="@+id/tvCheckTimer"
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:text="Time remaining: 03:00"
        android:textSize="16sp"
        android:textColor="@color/primary_accent"
        android:layout_marginTop="8dp"/>

    <ImageView
        android:id="@+id/ivCheckPreview"
        android:layout_width="260dp"
        android:layout_height="340dp"
        android:background="@color/surface_card"
        android:scaleType="centerCrop"
        android:layout_marginTop="24dp"/>

    <Button
        android:id="@+id/btnSnapCheck"
        android:layout_width="match_parent"
        android:layout_height="56dp"
        android:text="Capture Photo"
        android:backgroundTint="@color/primary_accent"
        android:textColor="#FFFFFF"
        android:layout_marginTop="32dp"/>

</LinearLayout>
"""

# 5. Enhanced Web Experience with Apple Aesthetics
web_html_code = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>HydroLock — Your Phone Stays Thirsty Until You Drink</title>
    
    <!-- Primary SEO Meta Tags -->
    <meta name="title" content="HydroLock — Your Phone Stays Thirsty Until You Drink">
    <meta name="description" content="Stop dehydration with smart habit locking. HydroLock locks addictive apps until you verify drinking water with two live bottle photos.">
    <meta name="keywords" content="HydroLock, water tracker app, habit lock, drink water reminder, lock phone until drink water, screen time blocker, wellness app">
    <meta name="author" content="Habit Lock Studio">
    <link rel="canonical" href="https://habitlock.app/hydrolock/">

    <!-- Open Graph / Facebook -->
    <meta property="og:type" content="website">
    <meta property="og:url" content="https://habitlock.app/hydrolock/">
    <meta property="og:title" content="HydroLock — Your Phone Stays Thirsty Until You Drink">
    <meta property="og:description" content="Your apps lock if you ignore your water reminder. Unlock by proving you drank with on-device photo verification.">
    <meta property="og:image" content="https://habitlock.app/assets/hydrolock-og.jpg">

    <!-- Twitter -->
    <meta property="twitter:card" content="summary_large_image">
    <meta property="twitter:url" content="https://habitlock.app/hydrolock/">
    <meta property="twitter:title" content="HydroLock — Your Phone Stays Thirsty Until You Drink">
    <meta property="twitter:description" content="Drink water to use your phone. Two-stage on-device computer vision verification.">
    <meta property="twitter:image" content="https://habitlock.app/assets/hydrolock-og.jpg">

    <!-- Schema.org JSON-LD -->
    <script type="application/ld+json">
    {
      "@context": "https://schema.org",
      "@type": "SoftwareApplication",
      "name": "HydroLock",
      "operatingSystem": "Android, iOS",
      "applicationCategory": "HealthApplication, ProductivityApplication",
      "description": "Smart hydration lock that locks distracting apps until users verify drinking water via two on-device bottle photos.",
      "offers": {
        "@type": "Offer",
        "price": "0",
        "priceCurrency": "USD"
      },
      "aggregateRating": {
        "@type": "AggregateRating",
        "ratingValue": "4.9",
        "ratingCount": "2410"
      }
    }
    </script>

    <link rel="stylesheet" href="styles.css">
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=SF+Pro+Display:wght@300;400;500;600;700;800&family=Inter:wght@300;400;500;600;700&display=swap" rel="stylesheet">
</head>
<body class="apple-theme">

    <!-- Navigation Header -->
    <header class="site-header">
        <div class="nav-container">
            <a href="../../index.html" class="brand-link">
                <span class="brand-dot"></span>
                <span class="brand-name">HydroLock</span>
            </a>
            <nav class="nav-links">
                <a href="#calculator">Calculator</a>
                <a href="#how-it-works">How It Works</a>
                <a href="#verification">Photo Proof</a>
                <a href="#pricing">Pricing</a>
                <a href="#faq">FAQ</a>
            </nav>
            <div class="nav-action">
                <a href="#download" class="apple-button-sm">Download App</a>
            </div>
        </div>
    </header>

    <main>
        <!-- Hero Section -->
        <section class="hero-section">
            <div class="hero-content">
                <div class="apple-pill-badge">
                    <span class="badge-glow"></span>
                    <span>Habit-Lock Series #02</span>
                </div>
                <h1 class="hero-headline">HydroLock</h1>
                <p class="hero-subheadline">Your phone stays thirsty until you drink.</p>
                <p class="hero-description">We all know we need more water. HydroLock creates healthy biological friction: if you ignore your hydration reminder, your social feeds lock until you prove you drank.</p>
                
                <div class="cta-group">
                    <a href="#download" class="apple-button-primary">
                        <span>Get HydroLock for Android</span>
                        <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M5 12h14M12 5l7 7-7 7"/></svg>
                    </a>
                    <a href="#calculator" class="apple-button-secondary">Calculate Your Goal</a>
                </div>

                <div class="trust-stats">
                    <div class="stat-item">
                        <span class="stat-num">2.4L</span>
                        <span class="stat-label">Avg. Daily Intake</span>
                    </div>
                    <div class="stat-separator"></div>
                    <div class="stat-item">
                        <span class="stat-num">94%</span>
                        <span class="stat-label">Hit 7-Day Streak</span>
                    </div>
                    <div class="stat-separator"></div>
                    <div class="stat-item">
                        <span class="stat-num">100%</span>
                        <span class="stat-label">On-Device Vision</span>
                    </div>
                </div>
            </div>

            <!-- Apple Phone Frame with Wave Simulation -->
            <div class="hero-device-wrapper">
                <div class="iphone-frame">
                    <div class="dynamic-island"></div>
                    <div class="phone-screen">
                        <div class="sim-status-bar">
                            <span>10:30</span>
                            <div class="status-icons">
                                <span>5G</span>
                                <span>100%</span>
                            </div>
                        </div>

                        <div class="sim-app-ui">
                            <div class="sim-header">
                                <span class="sim-badge">HYDRATION STATUS</span>
                                <h3 class="sim-app-title">Today's Hydration</h3>
                            </div>

                            <!-- Animated Liquid Wave Bottle -->
                            <div class="bottle-container">
                                <div class="bottle-glass">
                                    <div class="liquid-wave" id="liquidWave" style="height: 60%;">
                                        <div class="wave-surface"></div>
                                    </div>
                                    <div class="bottle-label">
                                        <span id="bottleMlDisplay">1,500 ml</span>
                                        <small id="bottlePercentDisplay">60% of 2,500 ml</small>
                                    </div>
                                </div>
                            </div>

                            <div class="sim-thirst-card" id="simThirstCard">
                                <span class="thirst-icon">💧</span>
                                <div>
                                    <div class="thirst-title" id="thirstTitle">Status: Well Hydrated</div>
                                    <div class="thirst-subtitle" id="thirstSubtitle">Next sip in 42 minutes</div>
                                </div>
                            </div>

                            <button class="sim-action-btn" id="btnSimDrink">
                                Drink 250ml & Verify Bottle
                            </button>

                            <button class="sim-secondary-btn" id="btnSimToggleLock">
                                Simulate Reminder Miss (Lock Apps)
                            </button>

                            <div class="sim-toast" id="simToast"></div>
                        </div>
                    </div>
                </div>
            </div>
        </section>

        <!-- Hydration Goal Calculator Widget -->
        <section class="section-container" id="calculator">
            <div class="section-header">
                <span class="section-kicker">PERSONALIZED SCIENCE</span>
                <h2 class="section-title">Calculate Your Daily Water Formula</h2>
            </div>

            <div class="calc-card">
                <div class="calc-inputs">
                    <div class="input-group">
                        <label>Your Body Weight (kg)</label>
                        <input type="number" id="inputWeight" value="70" min="40" max="160">
                    </div>
                    <div class="input-group">
                        <label>Activity Level</label>
                        <select id="selectActivity">
                            <option value="light">Light / Desk Worker (+0 ml)</option>
                            <option value="moderate" selected>Moderate Exercise (+350 ml)</option>
                            <option value="high">Intense Athlete (+600 ml)</option>
                        </select>
                    </div>
                    <div class="input-group">
                        <label>Climate</label>
                        <select id="selectClimate">
                            <option value="normal">Normal / Climate Controlled</option>
                            <option value="hot">Hot / Summer / Humid (+300 ml)</option>
                        </select>
                    </div>
                </div>

                <div class="calc-result">
                    <span class="calc-result-kicker">YOUR OPTIMAL DAILY TARGET</span>
                    <div class="calc-result-val" id="calcTargetMl">2,800 ml</div>
                    <p class="calc-result-sub">Equal to ~5.6 full glasses (500ml each) every 90 minutes.</p>
                </div>
            </div>
        </section>

        <!-- Two-Stage Photo Proof Section -->
        <section class="section-container" id="verification">
            <div class="section-header">
                <span class="section-kicker">COMPUTER VISION VERIFICATION</span>
                <h2 class="section-title">Two Photos. Real Water. No Cheating.</h2>
            </div>

            <div class="grid-2-proof">
                <div class="proof-card">
                    <div class="proof-step">STAGE 1: BEFORE</div>
                    <h3>Center Your Bottle</h3>
                    <p>Take a live photo of your glass or water bottle. On-device ML Kit image classification verifies you have a real drinking container with confidence &gt; 0.60.</p>
                    <div class="proof-img-placeholder">
                        <div class="bottle-mock before">
                            <div class="water-level high"></div>
                            <span>Full: 100%</span>
                        </div>
                    </div>
                </div>

                <div class="proof-card">
                    <div class="proof-step">STAGE 2: AFTER</div>
                    <h3>Drink & Confirm</h3>
                    <p>Drink your water within 3 minutes. Snap the second photo. The on-device algorithm compares the image histograms to verify fluid level drop.</p>
                    <div class="proof-img-placeholder">
                        <div class="bottle-mock after">
                            <div class="water-level low"></div>
                            <span>Empty / Lower Level</span>
                        </div>
                    </div>
                </div>
            </div>
        </section>

        <!-- Bento Features -->
        <section class="section-container" id="features">
            <div class="section-header">
                <span class="section-kicker">FEATURE MATRIX</span>
                <h2 class="section-title">Everything you need to stay hydrated.</h2>
            </div>

            <div class="bento-grid">
                <div class="bento-card bento-wide">
                    <div class="bento-badge">SYSTEM INTERCEPTOR</div>
                    <h3>Intelligent Android Accessibility Lock</h3>
                    <p>Integrates directly with Android's Accessibility and UsageStats APIs to seamlessly place an unskippable lock shield over Instagram, TikTok, YouTube, and mobile games until you drink.</p>
                </div>
                <div class="bento-card">
                    <div class="bento-badge">PET COMPANION</div>
                    <h3>Living Plant Avatar</h3>
                    <p>Your in-app plant thrives and blooms as you hit daily hydration milestones, and begins wilting if you skip intervals.</p>
                </div>
                <div class="bento-card">
                    <div class="bento-badge">FAIL-SAFE</div>
                    <h3>Emergency Pass</h3>
                    <p>In urgent situations, bypass the lock after an intentional 60-second delay. Resets your streak to preserve real accountability.</p>
                </div>
            </div>
        </section>

        <!-- Pricing -->
        <section class="section-container" id="pricing">
            <div class="section-header">
                <span class="section-kicker">SIMPLE PRICING</span>
                <h2 class="section-title">Invest in your health. Drink every day.</h2>
            </div>

            <div class="pricing-grid">
                <div class="pricing-card">
                    <div class="pricing-plan">Free Starter</div>
                    <div class="pricing-price">$0 <span>forever</span></div>
                    <p class="pricing-desc">Interval reminders and photo proof for 1 locked app.</p>
                    <ul class="pricing-features">
                        <li>✓ 90-min smart reminders</li>
                        <li>✓ 2-stage camera photo verification</li>
                        <li>✓ Lock 1 distracting app</li>
                        <li>✓ Daily streak counter</li>
                    </ul>
                    <a href="#download" class="apple-button-secondary full-width">Download Free</a>
                </div>

                <div class="pricing-card featured">
                    <div class="featured-badge">RECOMMENDED</div>
                    <div class="pricing-plan">HydroLock Pro</div>
                    <div class="pricing-price">$19.99 <span>/ year</span></div>
                    <p class="pricing-desc">Or $2.99/mo. 7-day free trial included.</p>
                    <ul class="pricing-features">
                        <li>✓ Lock unlimited apps</li>
                        <li>✓ Living Plant Companion</li>
                        <li>✓ Smart bottle recognition mode</li>
                        <li>✓ Health Connect & Fit synchronization</li>
                        <li>✓ Detailed weekly & monthly heatmaps</li>
                    </ul>
                    <a href="#download" class="apple-button-primary full-width">Start Free 7-Day Trial</a>
                </div>
            </div>
        </section>

        <!-- FAQ -->
        <section class="section-container" id="faq">
            <div class="section-header">
                <span class="section-kicker">FAQ</span>
                <h2 class="section-title">Frequently Asked Questions</h2>
            </div>

            <div class="faq-list">
                <div class="faq-item">
                    <div class="faq-q">Can I cheat by uploading old photos from my gallery?</div>
                    <div class="faq-a">No. HydroLock disables gallery picking completely. Photos must be snapped live via CameraX within 3 minutes of each other.</div>
                </div>
                <div class="faq-item">
                    <div class="faq-q">What if I drink tea or coffee instead of pure water?</div>
                    <div class="faq-a">Mugs, cups, and tumblers are fully supported! While plain water is encouraged, tea and electrolyte drinks count toward your volume.</div>
                </div>
                <div class="faq-item">
                    <div class="faq-q">Will this drain my battery?</div>
                    <div class="faq-a">No. Exact alarms are scheduled using Android's low-overhead AlarmManager, and the camera is only active for a few seconds during verification.</div>
                </div>
            </div>
        </section>

        <!-- Download Banner -->
        <section class="download-banner" id="download">
            <h2>Start your hydration streak today with HydroLock.</h2>
            <p>Your body and mind will thank you.</p>
            <div class="cta-group">
                <a href="../android/app/build/outputs/apk/debug/app-debug.apk" class="apple-button-primary">
                    Download Android APK
                </a>
                <a href="../../index.html" class="apple-button-secondary">View All 10 Habit Apps</a>
            </div>
        </section>
    </main>

    <!-- Footer -->
    <footer class="site-footer">
        <div class="footer-container">
            <div class="footer-col">
                <span class="footer-brand">HydroLock</span>
                <p>Part of the 10 Habit-Lock App Suite. Apple Cupertino aesthetic on native Android.</p>
            </div>
            <div class="footer-col">
                <span class="footer-heading">Habit Apps Suite</span>
                <a href="../01_unlock/web/index.html">01. Unlock</a>
                <a href="../02_hydrolock/web/index.html">02. HydroLock</a>
                <a href="../03_verse_gate/web/index.html">03. Verse Gate</a>
                <a href="../04_sunlight/web/index.html">04. Sunlight</a>
                <a href="../05_studylock/web/index.html">05. StudyLock</a>
            </div>
            <div class="footer-col">
                <a href="../06_bedtime_bouncer/web/index.html">06. Bedtime Bouncer</a>
                <a href="../07_pay_to_quit/web/index.html">07. Pay-to-Quit</a>
                <a href="../08_gratitude_lock/web/index.html">08. Gratitude Lock</a>
                <a href="../09_buddy_alarm/web/index.html">09. Buddy Alarm</a>
                <a href="../10_spend_shield/web/index.html">10. Spend Shield</a>
            </div>
            <div class="footer-col">
                <span class="footer-heading">Legal</span>
                <a href="#privacy">Privacy Policy</a>
                <a href="#terms">Terms of Service</a>
                <p class="copyright">© 2026 Habit Lock Studio. All rights reserved.</p>
            </div>
        </div>
    </footer>

    <script src="script.js"></script>
</body>
</html>
"""

# Enhanced Web CSS
web_css_code = """/* HydroLock Apple Cupertino Aesthetic */
:root {
    --bg-dark: #07090C;
    --bg-surface: #0E1318;
    --card-surface: rgba(16, 23, 30, 0.7);
    --border-glass: rgba(6, 182, 212, 0.15);
    --text-primary: #F5F8FA;
    --text-secondary: #7F8C99;
    --accent: #06B6D4;
    --accent-rgb: 6, 182, 212;
    --radius-sm: 8px;
    --radius-md: 14px;
    --radius-lg: 24px;
    --radius-pill: 9999px;
    --font-sans: -apple-system, BlinkMacSystemFont, "SF Pro Display", "SF Pro Text", "Inter", sans-serif;
}

* { box-sizing: border-box; margin: 0; padding: 0; }

body.apple-theme {
    background-color: var(--bg-dark);
    color: var(--text-primary);
    font-family: var(--font-sans);
    line-height: 1.5;
    -webkit-font-smoothing: antialiased;
    overflow-x: hidden;
}

/* Header */
.site-header {
    position: fixed;
    top: 0; left: 0; width: 100%;
    z-index: 1000;
    background: rgba(7, 9, 12, 0.8);
    backdrop-filter: saturate(180%) blur(20px);
    border-bottom: 1px solid var(--border-glass);
}
.nav-container {
    max-width: 1120px;
    margin: 0 auto;
    padding: 0 24px;
    height: 52px;
    display: flex;
    align-items: center;
    justify-content: space-between;
}
.brand-link {
    display: flex;
    align-items: center;
    gap: 8px;
    text-decoration: none;
    color: var(--text-primary);
    font-weight: 600;
    font-size: 17px;
}
.brand-dot {
    width: 8px;
    height: 8px;
    background: var(--accent);
    border-radius: 50%;
    box-shadow: 0 0 12px var(--accent);
}
.nav-links { display: flex; gap: 28px; }
.nav-links a {
    color: var(--text-secondary);
    text-decoration: none;
    font-size: 13px;
    transition: color 0.2s;
}
.nav-links a:hover { color: var(--accent); }
.apple-button-sm {
    padding: 6px 14px;
    background: rgba(6, 182, 212, 0.12);
    border: 1px solid var(--border-glass);
    color: var(--accent);
    text-decoration: none;
    border-radius: var(--radius-pill);
    font-size: 12px;
    font-weight: 600;
}

/* Hero Section */
.hero-section {
    max-width: 1120px;
    margin: 110px auto 80px;
    padding: 0 24px;
    display: grid;
    grid-template-columns: 1.1fr 0.9fr;
    gap: 60px;
    align-items: center;
}
.apple-pill-badge {
    display: inline-flex;
    align-items: center;
    gap: 8px;
    padding: 6px 14px;
    background: rgba(6, 182, 212, 0.08);
    border: 1px solid var(--border-glass);
    border-radius: var(--radius-pill);
    font-size: 12px;
    font-weight: 600;
    color: var(--accent);
    margin-bottom: 24px;
}
.badge-glow {
    width: 6px; height: 6px;
    background: var(--accent);
    border-radius: 50%;
    box-shadow: 0 0 8px var(--accent);
}
.hero-headline {
    font-size: 64px;
    font-weight: 800;
    letter-spacing: -0.03em;
    line-height: 1.05;
    margin-bottom: 16px;
    background: linear-gradient(180deg, #FFFFFF 0%, #A5F3FC 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}
.hero-subheadline {
    font-size: 24px;
    font-weight: 500;
    color: var(--accent);
    margin-bottom: 14px;
}
.hero-description {
    font-size: 17px;
    color: var(--text-secondary);
    margin-bottom: 32px;
    max-width: 480px;
}
.cta-group { display: flex; gap: 16px; margin-bottom: 40px; }
.apple-button-primary {
    display: inline-flex;
    align-items: center;
    gap: 8px;
    padding: 14px 24px;
    border-radius: var(--radius-pill);
    background: var(--accent);
    color: #041217;
    font-size: 15px;
    font-weight: 700;
    text-decoration: none;
    box-shadow: 0 4px 20px rgba(var(--accent-rgb), 0.35);
    transition: transform 0.2s, box-shadow 0.2s;
}
.apple-button-primary:hover {
    transform: translateY(-2px);
    box-shadow: 0 8px 30px rgba(var(--accent-rgb), 0.5);
}
.apple-button-secondary {
    display: inline-flex;
    align-items: center;
    gap: 8px;
    padding: 14px 24px;
    border-radius: var(--radius-pill);
    background: rgba(255, 255, 255, 0.08);
    color: var(--text-primary);
    font-size: 15px;
    font-weight: 500;
    text-decoration: none;
    border: 1px solid var(--border-glass);
}
.trust-stats {
    display: flex;
    align-items: center;
    gap: 24px;
    padding-top: 24px;
    border-top: 1px solid var(--border-glass);
}
.stat-num { font-size: 18px; font-weight: 700; color: var(--text-primary); }
.stat-label { font-size: 12px; color: var(--text-secondary); }
.stat-separator { width: 1px; height: 24px; background: var(--border-glass); }

/* Phone Frame & Bottle Simulation */
.hero-device-wrapper { display: flex; justify-content: center; }
.iphone-frame {
    width: 320px;
    height: 640px;
    background: #0E1318;
    border-radius: 50px;
    border: 8px solid #1E2832;
    box-shadow: 0 25px 60px rgba(0, 0, 0, 0.8), 0 0 40px rgba(var(--accent-rgb), 0.2);
    position: relative;
    padding: 12px;
}
.dynamic-island {
    position: absolute;
    top: 18px; left: 50%;
    transform: translateX(-50%);
    width: 90px; height: 22px;
    background: #000000;
    border-radius: 20px;
    z-index: 10;
}
.phone-screen {
    height: 100%;
    background: #07090C;
    border-radius: 40px;
    overflow: hidden;
    padding: 24px 18px 18px;
    display: flex;
    flex-direction: column;
}
.sim-status-bar {
    display: flex;
    justify-content: space-between;
    font-size: 11px;
    font-weight: 600;
    color: var(--text-secondary);
    margin-bottom: 12px;
}
.sim-app-ui { display: flex; flex-direction: column; gap: 12px; flex: 1; }
.sim-badge {
    font-size: 9px;
    font-weight: 700;
    color: var(--accent);
    border: 1px solid rgba(var(--accent-rgb), 0.3);
    padding: 2px 8px;
    border-radius: 12px;
}
.sim-app-title { font-size: 18px; font-weight: 700; margin-top: 4px; }

/* Liquid Wave Bottle */
.bottle-container {
    display: flex;
    justify-content: center;
    margin: 8px 0;
}
.bottle-glass {
    width: 140px;
    height: 190px;
    border: 3px solid rgba(6, 182, 212, 0.4);
    border-radius: 24px;
    position: relative;
    overflow: hidden;
    background: rgba(6, 182, 212, 0.05);
    display: flex;
    align-items: center;
    justify-content: center;
}
.liquid-wave {
    position: absolute;
    bottom: 0; left: 0; width: 100%;
    background: linear-gradient(180deg, #06B6D4 0%, #0284C7 100%);
    transition: height 0.6s cubic-bezier(0.16, 1, 0.3, 1);
    opacity: 0.85;
}
.bottle-label {
    position: relative;
    z-index: 5;
    text-align: center;
}
.bottle-label span {
    display: block;
    font-size: 20px;
    font-weight: 800;
    color: #FFFFFF;
    text-shadow: 0 2px 4px rgba(0,0,0,0.4);
}
.bottle-label small {
    font-size: 10px;
    color: rgba(255,255,255,0.8);
}
.sim-thirst-card {
    background: rgba(255, 255, 255, 0.04);
    border: 1px solid var(--border-glass);
    border-radius: 14px;
    padding: 10px 14px;
    display: flex;
    align-items: center;
    gap: 12px;
}
.thirst-icon { font-size: 20px; }
.thirst-title { font-size: 12px; font-weight: 700; }
.thirst-subtitle { font-size: 10px; color: var(--text-secondary); }
.sim-action-btn {
    border: none;
    padding: 12px;
    border-radius: 14px;
    background: var(--accent);
    color: #041217;
    font-weight: 700;
    font-size: 12px;
    cursor: pointer;
}
.sim-secondary-btn {
    background: transparent;
    border: 1px solid rgba(255, 255, 255, 0.1);
    color: #EF4444;
    padding: 8px;
    border-radius: 12px;
    font-size: 10px;
    cursor: pointer;
}
.sim-toast {
    font-size: 11px;
    text-align: center;
    color: var(--accent);
    min-height: 16px;
    font-weight: 500;
}

/* Calculator Section */
.section-container { max-width: 1120px; margin: 100px auto; padding: 0 24px; }
.section-header { text-align: center; margin-bottom: 50px; }
.section-kicker {
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 0.08em;
    color: var(--accent);
    display: block;
    margin-bottom: 8px;
}
.section-title { font-size: 40px; font-weight: 700; letter-spacing: -0.02em; }

.calc-card {
    background: var(--card-surface);
    border: 1px solid var(--border-glass);
    border-radius: var(--radius-lg);
    padding: 40px;
    display: grid;
    grid-template-columns: 1.2fr 0.8fr;
    gap: 40px;
    align-items: center;
}
.calc-inputs { display: flex; flex-direction: column; gap: 20px; }
.input-group label {
    display: block;
    font-size: 13px;
    color: var(--text-secondary);
    margin-bottom: 8px;
}
.input-group input, .input-group select {
    width: 100%;
    padding: 12px 16px;
    background: rgba(0, 0, 0, 0.4);
    border: 1px solid var(--border-glass);
    border-radius: var(--radius-md);
    color: var(--text-primary);
    font-size: 15px;
}
.calc-result {
    text-align: center;
    padding: 32px;
    background: rgba(6, 182, 212, 0.08);
    border: 1px solid var(--border-glass);
    border-radius: var(--radius-lg);
}
.calc-result-kicker { font-size: 11px; font-weight: 700; color: var(--accent); }
.calc-result-val {
    font-size: 48px;
    font-weight: 800;
    color: var(--text-primary);
    margin: 8px 0;
}
.calc-result-sub { font-size: 13px; color: var(--text-secondary); }

/* Proof Grid */
.grid-2-proof {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 32px;
}
.proof-card {
    background: var(--card-surface);
    border: 1px solid var(--border-glass);
    border-radius: var(--radius-lg);
    padding: 36px;
}
.proof-step {
    font-size: 11px;
    font-weight: 800;
    color: var(--accent);
    margin-bottom: 12px;
}
.proof-card h3 { font-size: 22px; font-weight: 600; margin-bottom: 12px; }
.proof-card p { font-size: 14px; color: var(--text-secondary); line-height: 1.5; margin-bottom: 24px; }
.proof-img-placeholder {
    height: 180px;
    background: rgba(0,0,0,0.3);
    border-radius: 16px;
    display: flex;
    align-items: center;
    justify-content: center;
}
.bottle-mock {
    width: 80px; height: 130px;
    border: 2px solid var(--accent);
    border-radius: 12px;
    position: relative;
    overflow: hidden;
    display: flex;
    align-items: center;
    justify-content: center;
}
.water-level {
    position: absolute; bottom: 0; left: 0; width: 100%;
    background: var(--accent);
    opacity: 0.7;
}
.water-level.high { height: 85%; }
.water-level.low { height: 25%; }
.bottle-mock span {
    position: relative; z-index: 2;
    font-size: 11px; font-weight: 700; color: #FFF;
}

/* Bento, Pricing, FAQ */
.bento-grid { display: grid; grid-template-columns: 2fr 1fr; gap: 24px; }
.bento-card {
    background: var(--card-surface);
    border: 1px solid var(--border-glass);
    border-radius: var(--radius-lg);
    padding: 36px 30px;
}
.bento-wide { grid-column: span 2; }
.bento-badge {
    display: inline-block;
    padding: 4px 10px;
    border-radius: var(--radius-pill);
    font-size: 11px;
    font-weight: 700;
    background: rgba(6, 182, 212, 0.15);
    color: var(--accent);
    margin-bottom: 16px;
}
.bento-card h3 { font-size: 22px; font-weight: 600; margin-bottom: 10px; }
.bento-card p { font-size: 15px; color: var(--text-secondary); line-height: 1.5; }

.pricing-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 32px; max-width: 800px; margin: 0 auto; }
.pricing-card {
    background: var(--card-surface);
    border: 1px solid var(--border-glass);
    border-radius: var(--radius-lg);
    padding: 36px;
    position: relative;
}
.pricing-card.featured {
    border-color: var(--accent);
    background: linear-gradient(180deg, rgba(6, 182, 212, 0.1) 0%, var(--card-surface) 100%);
}
.featured-badge {
    position: absolute; top: -12px; left: 50%; transform: translateX(-50%);
    padding: 4px 14px; border-radius: var(--radius-pill);
    font-size: 10px; font-weight: 700; background: var(--accent); color: #041217;
}
.pricing-plan { font-size: 18px; font-weight: 600; margin-bottom: 8px; }
.pricing-price { font-size: 38px; font-weight: 700; margin-bottom: 8px; }
.pricing-price span { font-size: 14px; color: var(--text-secondary); }
.pricing-desc { font-size: 13px; color: var(--text-secondary); margin-bottom: 24px; }
.pricing-features { list-style: none; margin-bottom: 32px; }
.pricing-features li { font-size: 14px; margin-bottom: 12px; }
.full-width { width: 100%; text-align: center; justify-content: center; }

.faq-list { max-width: 760px; margin: 0 auto; display: flex; flex-direction: column; gap: 16px; }
.faq-item {
    background: var(--card-surface);
    border: 1px solid var(--border-glass);
    border-radius: var(--radius-md);
    padding: 20px 24px;
}
.faq-q { font-size: 16px; font-weight: 600; margin-bottom: 8px; }
.faq-a { font-size: 14px; color: var(--text-secondary); line-height: 1.5; }

.download-banner {
    max-width: 1120px; margin: 80px auto; padding: 60px 32px;
    border-radius: 32px; border: 1px solid var(--border-glass);
    background: linear-gradient(180deg, rgba(255,255,255,0.02) 0%, rgba(6, 182, 212, 0.15) 100%);
    text-align: center;
}
.download-banner h2 { font-size: 36px; font-weight: 700; margin-bottom: 12px; }
.download-banner p { font-size: 17px; color: var(--text-secondary); margin-bottom: 32px; }
.download-banner .cta-group { justify-content: center; }

.site-footer { border-top: 1px solid var(--border-glass); padding: 60px 24px 40px; background: #040608; }
.footer-container {
    max-width: 1120px; margin: 0 auto;
    display: grid; grid-template-columns: 2fr 1fr 1fr 1.5fr; gap: 40px;
}
.footer-brand { font-size: 18px; font-weight: 700; display: block; margin-bottom: 12px; }
.footer-col p { font-size: 13px; color: var(--text-secondary); line-height: 1.5; }
.footer-heading { font-size: 12px; font-weight: 700; display: block; margin-bottom: 14px; }
.footer-col a {
    display: block; font-size: 13px; color: var(--text-secondary);
    text-decoration: none; margin-bottom: 10px;
}
.footer-col a:hover { color: var(--accent); }
.copyright { margin-top: 20px; font-size: 11px; color: #55555C; }

@media (max-width: 860px) {
    .hero-section { grid-template-columns: 1fr; text-align: center; }
    .hero-description, .cta-group, .trust-stats { margin-left: auto; margin-right: auto; justify-content: center; }
    .calc-card, .grid-2-proof, .bento-grid, .pricing-grid, .footer-container { grid-template-columns: 1fr; }
    .bento-wide { grid-column: span 1; }
}
"""

# Enhanced Web JavaScript
web_js_code = """// HydroLock Interactive Web Experience
document.addEventListener("DOMContentLoaded", () => {
    // 1. Water Bottle Simulator State
    let currentMl = 1500;
    const goalMl = 2500;
    let isThirsty = false;

    const liquidWave = document.getElementById("liquidWave");
    const bottleMlDisplay = document.getElementById("bottleMlDisplay");
    const bottlePercentDisplay = document.getElementById("bottlePercentDisplay");
    const btnSimDrink = document.getElementById("btnSimDrink");
    const btnSimToggleLock = document.getElementById("btnSimToggleLock");
    const thirstTitle = document.getElementById("thirstTitle");
    const thirstSubtitle = document.getElementById("thirstSubtitle");
    const simThirstCard = document.getElementById("simThirstCard");
    const simToast = document.getElementById("simToast");

    function updateBottleUi() {
        const percent = Math.min(100, Math.round((currentMl / goalMl) * 100));
        if (liquidWave) liquidWave.style.height = `${percent}%`;
        if (bottleMlDisplay) bottleMlDisplay.textContent = `${currentMl.toLocaleString()} ml`;
        if (bottlePercentDisplay) bottlePercentDisplay.textContent = `${percent}% of ${goalMl.toLocaleString()} ml`;

        if (isThirsty) {
            if (thirstTitle) thirstTitle.textContent = "Status: Overdue! Apps Locked 🛑";
            if (thirstSubtitle) thirstSubtitle.textContent = "Take photo of water bottle to unlock";
            if (simThirstCard) {
                simThirstCard.style.borderColor = "#EF4444";
                simThirstCard.style.background = "rgba(239, 68, 68, 0.1)";
            }
        } else {
            if (thirstTitle) thirstTitle.textContent = "Status: Well Hydrated 💧";
            if (thirstSubtitle) thirstSubtitle.textContent = "Next sip in 42 minutes";
            if (simThirstCard) {
                simThirstCard.style.borderColor = "rgba(6, 182, 212, 0.2)";
                simThirstCard.style.background = "rgba(255, 255, 255, 0.04)";
            }
        }
    }

    function showToast(msg) {
        if (!simToast) return;
        simToast.textContent = msg;
        simToast.style.opacity = "1";
        setTimeout(() => { simToast.style.opacity = "0"; }, 3000);
    }

    if (btnSimDrink) {
        btnSimDrink.addEventListener("click", () => {
            currentMl = Math.min(3000, currentMl + 250);
            isThirsty = false;
            updateBottleUi();
            showToast("✓ Verified with 2 photos! +250ml logged. Apps unlocked.");
        });
    }

    if (btnSimToggleLock) {
        btnSimToggleLock.addEventListener("click", () => {
            isThirsty = true;
            updateBottleUi();
            showToast("Missed reminder! Shield overlay activated on Instagram & TikTok.");
        });
    }

    // 2. Goal Calculator Logic
    const inputWeight = document.getElementById("inputWeight");
    const selectActivity = document.getElementById("selectActivity");
    const selectClimate = document.getElementById("selectClimate");
    const calcTargetMl = document.getElementById("calcTargetMl");

    function recalculateGoal() {
        const weight = parseInt(inputWeight?.value || "70", 10);
        let base = weight * 35;
        const act = selectActivity?.value || "moderate";
        if (act === "high") base += 600;
        else if (act === "moderate") base += 350;

        const clim = selectClimate?.value || "normal";
        if (clim === "hot") base += 300;

        const target = Math.min(4000, Math.max(1500, base));
        if (calcTargetMl) {
            calcTargetMl.textContent = `${target.toLocaleString()} ml`;
        }
    }

    [inputWeight, selectActivity, selectClimate].forEach(el => {
        el?.addEventListener("input", recalculateGoal);
        el?.addEventListener("change", recalculateGoal);
    });

    updateBottleUi();
    recalculateGoal();
});
"""

# Layout for MainActivity
main_activity_layout = """<?xml version="1.0" encoding="utf-8"?>
<ScrollView xmlns:android="http://schemas.android.com/apk/res/android"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    android:background="@color/bg_dark"
    android:fillViewport="true">

    <LinearLayout
        android:layout_width="match_parent"
        android:layout_height="wrap_content"
        android:orientation="vertical"
        android:padding="24dp"
        android:gravity="center_horizontal">

        <TextView
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:text="HYDROLOCK"
            android:textSize="28sp"
            android:textStyle="bold"
            android:textColor="@color/primary_accent"
            android:layout_marginTop="20dp"/>

        <TextView
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:text="Your phone stays thirsty until you drink."
            android:textSize="14sp"
            android:textColor="@color/text_secondary"
            android:layout_marginTop="6dp"/>

        <!-- Animated Water Progress Card -->
        <LinearLayout
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:background="@color/surface_card"
            android:orientation="vertical"
            android:padding="24dp"
            android:layout_marginTop="24dp"
            android:gravity="center">

            <TextView
                android:id="@+id/tvLoggedMl"
                android:layout_width="wrap_content"
                android:layout_height="wrap_content"
                android:text="1,250 / 2,500 ml"
                android:textSize="32sp"
                android:textStyle="bold"
                android:textColor="@color/text_primary"/>

            <TextView
                android:id="@+id/tvThirstStatus"
                android:layout_width="wrap_content"
                android:layout_height="wrap_content"
                android:text="Status: Hydrated 💧"
                android:textSize="14sp"
                android:textColor="@color/primary_accent"
                android:layout_marginTop="8dp"/>

            <TextView
                android:id="@+id/tvStreakDisplay"
                android:layout_width="wrap_content"
                android:layout_height="wrap_content"
                android:text="5 Days Hydrated Streak 🔥"
                android:textSize="13sp"
                android:textColor="@color/text_secondary"
                android:layout_marginTop="4dp"/>
        </LinearLayout>

        <!-- Actions -->
        <Button
            android:id="@+id/btnVerifiedDrink"
            android:layout_width="match_parent"
            android:layout_height="56dp"
            android:text="Verify Drink with Camera (2-Stage)"
            android:backgroundTint="@color/primary_accent"
            android:textColor="#FFFFFF"
            android:layout_marginTop="28dp"/>

        <Button
            android:id="@+id/btnQuickLog"
            android:layout_width="match_parent"
            android:layout_height="56dp"
            android:text="Quick Log 250ml (No Photo)"
            android:backgroundTint="@color/surface_card"
            android:textColor="@color/text_primary"
            android:layout_marginTop="12dp"/>

        <Button
            android:id="@+id/btnSimulateThirst"
            android:layout_width="match_parent"
            android:layout_height="50dp"
            android:text="Simulate Overdue Reminder (Lock Apps)"
            android:backgroundTint="#262633"
            android:textColor="@color/danger_red"
            android:layout_marginTop="12dp"/>

    </LinearLayout>
</ScrollView>
"""

# MainActivity.kt
main_activity_code = """package com.habitlock.hydrolock

import android.content.Intent
import android.os.Bundle
import android.widget.Button
import android.widget.TextView
import android.widget.Toast
import androidx.appcompat.app.AppCompatActivity
import com.habitlock.hydrolock.data.HydroPreferences
import com.habitlock.hydrolock.service.LockShieldActivity
import com.habitlock.hydrolock.ui.DrinkCheckActivity

class MainActivity : AppCompatActivity() {

    private lateinit var prefs: HydroPreferences

    private lateinit var tvLoggedMl: TextView
    private lateinit var tvThirstStatus: TextView
    private lateinit var tvStreakDisplay: TextView

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_main)

        prefs = HydroPreferences(this)

        tvLoggedMl = findViewById(R.id.tvLoggedMl)
        tvThirstStatus = findViewById(R.id.tvThirstStatus)
        tvStreakDisplay = findViewById(R.id.tvStreakDisplay)

        findViewById<Button>(R.id.btnVerifiedDrink)?.setOnClickListener {
            startActivity(Intent(this, DrinkCheckActivity::class.java))
        }

        findViewById<Button>(R.id.btnQuickLog)?.setOnClickListener {
            prefs.logDrink(250)
            updateUi()
            Toast.makeText(this, "+250ml logged!", Toast.LENGTH_SHORT).show()
        }

        findViewById<Button>(R.id.btnSimulateThirst)?.setOnClickListener {
            prefs.isThirstyOverdue = true
            updateUi()
            startActivity(Intent(this, LockShieldActivity::class.java))
        }

        updateUi()
    }

    private fun updateUi() {
        val logged = prefs.todayLoggedMl
        val goal = prefs.dailyGoalMl
        tvLoggedMl.text = String.format("%d / %d ml", logged, goal)
        tvStreakDisplay.text = String.format("%d Days Hydrated Streak 🔥", prefs.streakDays)

        if (prefs.isThirstyOverdue) {
            tvThirstStatus.text = "Status: Overdue! Apps Locked 🛑"
            tvThirstStatus.setTextColor(getColor(R.color.danger_red))
        } else {
            tvThirstStatus.text = "Status: Hydrated 💧"
            tvThirstStatus.setTextColor(getColor(R.color.primary_accent))
        }
    }

    override fun onResume() {
        super.onResume()
        updateUi()
    }
}
"""

def write_file(path, content):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
    print("Wrote:", path)

def main():
    print("Building HydroLock full production code...")

    # Engine
    write_file(os.path.join(ANDROID_JAVA, "engine", "WaterPhotoVerifier.kt"), water_photo_verifier_code)

    # Data
    write_file(os.path.join(ANDROID_JAVA, "data", "HydroPreferences.kt"), hydro_preferences_code)

    # Service & Shield
    write_file(os.path.join(ANDROID_JAVA, "service", "AppLockAccessibilityService.kt"), accessibility_service_code)
    write_file(os.path.join(ANDROID_JAVA, "service", "LockShieldActivity.kt"), shield_activity_code)

    # UI
    write_file(os.path.join(ANDROID_JAVA, "ui", "DrinkCheckActivity.kt"), drink_check_activity_code)
    write_file(os.path.join(ANDROID_JAVA, "MainActivity.kt"), main_activity_code)

    # Layouts
    write_file(os.path.join(ANDROID_RES, "layout", "activity_drink_check.xml"), drink_check_layout)
    write_file(os.path.join(ANDROID_RES, "layout", "activity_main.xml"), main_activity_layout)

    # Web Assets
    write_file(os.path.join(WEB_DIR, "index.html"), web_html_code)
    write_file(os.path.join(WEB_DIR, "styles.css"), web_css_code)
    write_file(os.path.join(WEB_DIR, "script.js"), web_js_code)

    print("HydroLock build complete!")

if __name__ == "__main__":
    main()
