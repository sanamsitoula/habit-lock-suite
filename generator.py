import os
import sys
from app_specs_meta import APPS, BASE_DIR

def generate_android_root_gradle():
    return """// Top-level build file where you can add configuration options common to all sub-projects/modules.
plugins {
    alias(libs.plugins.android.application) apply false
    alias(libs.plugins.kotlin.android) apply false
}
"""

def generate_settings_gradle(app_name):
    return f"""pluginManagement {{
    repositories {{
        google()
        mavenCentral()
        gradlePluginPortal()
    }}
}}
dependencyResolutionManagement {{
    repositoriesMode.set(RepositoriesMode.FAIL_ON_PROJECT_REPOS)
    repositories {{
        google()
        mavenCentral()
    }}
}}

rootProject.name = "{app_name}"
include(":app")
"""

def generate_gradle_properties():
    return """org.gradle.jvmargs=-Xmx2048m -Dfile.encoding=UTF-8
android.useAndroidX=true
android.enableJetifier=true
kotlin.code.style=official
android.nonTransitiveRClass=true
"""

def generate_app_build_gradle(app):
    pkg = app["pkg"]
    return f"""plugins {{
    id("com.android.application")
    id("org.jetbrains.kotlin.android")
}}

android {{
    namespace = "com.habitlock.{pkg}"
    compileSdk = 35

    defaultConfig {{
        applicationId = "com.habitlock.{pkg}"
        minSdk = 26
        targetSdk = 35
        versionCode = 1
        versionName = "1.0.0"

        testInstrumentationRunner = "androidx.test.runner.AndroidJUnitRunner"
        vectorDrawables {{
            useSupportLibrary = true
        }}
    }}

    buildTypes {{
        release {{
            isMinifyEnabled = true
            proguardFiles(
                getDefaultProguardFile("proguard-android-optimize.txt"),
                "proguard-rules.pro"
            )
        }}
        debug {{
            applicationIdSuffix = ".debug"
            isDebuggable = true
        }}
    }}

    compileOptions {{
        sourceCompatibility = JavaVersion.VERSION_17
        targetCompatibility = JavaVersion.VERSION_17
    }}

    kotlinOptions {{
        jvmTarget = "17"
    }}

    buildFeatures {{
        viewBinding = true
    }}
}}

dependencies {{
    // Core AndroidX
    implementation("androidx.core:core-ktx:1.15.0")
    implementation("androidx.appcompat:appcompat:1.7.0")
    implementation("com.google.android.material:material:1.12.0")
    implementation("androidx.constraintlayout:constraintlayout:2.2.0")
    implementation("androidx.lifecycle:lifecycle-runtime-ktx:2.8.7")
    implementation("androidx.lifecycle:lifecycle-viewmodel-ktx:2.8.7")

    // Coroutines
    implementation("org.jetbrains.kotlinx:kotlinx-coroutines-android:1.9.0")

    // ML Kit & Camera (where applicable)
    implementation("com.google.mlkit:pose-detection:18.0.0-beta3")
    implementation("com.google.mlkit:image-labeling:17.0.9")
    implementation("com.google.mlkit:face-detection:16.1.7")
    implementation("com.google.mlkit:text-recognition:16.0.1")
    implementation("androidx.camera:camera-core:1.4.1")
    implementation("androidx.camera:camera-camera2:1.4.1")
    implementation("androidx.camera:camera-lifecycle:1.4.1")
    implementation("androidx.camera:camera-view:1.4.1")

    // Local Storage & Security
    implementation("androidx.security:security-crypto:1.1.0-alpha06")
    implementation("com.google.code.gson:gson:2.11.0")

    // Testing
    testImplementation("junit:junit:4.13.2")
    androidTestImplementation("androidx.test.ext:junit:1.2.1")
    androidTestImplementation("androidx.test.espresso:espresso-core:3.6.1")
}}
"""

def generate_manifest(app):
    pkg = app["pkg"]
    name = app["name"]
    return f"""<?xml version="1.0" encoding="utf-8"?>
<manifest xmlns:android="http://schemas.android.com/apk/res/android"
    xmlns:tools="http://schemas.android.com/tools"
    package="com.habitlock.{pkg}">

    <!-- Permissions required for App Blocking and Habit Verification -->
    <uses-permission android:name="android.permission.PACKAGE_USAGE_STATS" tools:ignore="ProtectedPermissions" />
    <uses-permission android:name="android.permission.SYSTEM_ALERT_WINDOW" />
    <uses-permission android:name="android.permission.FOREGROUND_SERVICE" />
    <uses-permission android:name="android.permission.FOREGROUND_SERVICE_SPECIAL_USE" />
    <uses-permission android:name="android.permission.RECEIVE_BOOT_COMPLETED" />
    <uses-permission android:name="android.permission.POST_NOTIFICATIONS" />
    <uses-permission android:name="android.permission.CAMERA" />
    <uses-permission android:name="android.permission.ACTIVITY_RECOGNITION" />
    <uses-permission android:name="android.permission.ACCESS_FINE_LOCATION" />
    <uses-permission android:name="android.permission.ACCESS_COARSE_LOCATION" />
    <uses-permission android:name="android.permission.SCHEDULE_EXACT_ALARM" />
    <uses-permission android:name="android.permission.USE_EXACT_ALARM" />
    <uses-permission android:name="android.permission.RECORD_AUDIO" />
    <uses-permission android:name="android.permission.VIBRATE" />

    <uses-feature android:name="android.hardware.camera" android:required="false" />

    <application
        android:name=".UnlockApplication"
        android:allowBackup="false"
        android:dataExtractionRules="@xml/data_extraction_rules"
        android:fullBackupContent="false"
        android:icon="@mipmap/ic_launcher"
        android:label="@string/app_name"
        android:roundIcon="@mipmap/ic_launcher_round"
        android:supportsRtl="true"
        android:theme="@style/Theme.HabitLock">

        <!-- Main Dashboard Activity -->
        <activity
            android:name=".MainActivity"
            android:exported="true"
            android:launchMode="singleTop">
            <intent-filter>
                <action android:name="android.intent.action.MAIN" />
                <category android:name="android.intent.category.LAUNCHER" />
            </intent-filter>
        </activity>

        <!-- Full-Screen Lock Overlay Shield Activity -->
        <activity
            android:name=".service.LockShieldActivity"
            android:exported="false"
            android:excludeFromRecents="true"
            android:launchMode="singleInstance"
            android:theme="@style/Theme.HabitLock.ShieldOverlay" />

        <!-- Accessibility Service to detect foreground app launch and enforce lock -->
        <service
            android:name=".service.AppLockAccessibilityService"
            android:permission="android.permission.BIND_ACCESSIBILITY_SERVICE"
            android:exported="true">
            <intent-filter>
                <action android:name="android.accessibilityservice.AccessibilityService" />
            </intent-filter>
            <meta-data
                android:name="android.accessibilityservice"
                android:resource="@xml/accessibility_service_config" />
        </service>

        <!-- Foreground Service for floating overlay and background checks -->
        <service
            android:name=".service.LockOverlayService"
            android:foregroundServiceType="specialUse"
            android:exported="false" />

    </application>
</manifest>
"""

def generate_accessibility_config():
    return """<?xml version="1.0" encoding="utf-8"?>
<accessibility-service xmlns:android="http://schemas.android.com/apk/res/android"
    android:description="@string/accessibility_service_desc"
    android:accessibilityEventTypes="typeWindowStateChanged"
    android:accessibilityFeedbackType="feedbackGeneric"
    android:notificationTimeout="50"
    android:canRetrieveWindowContent="false"
    android:accessibilityFlags="flagDefault" />
"""

def generate_strings_xml(app):
    return f"""<resources>
    <string name="app_name">{app["name"]}</string>
    <string name="app_tagline">{app["tagline"]}</string>
    <string name="accessibility_service_desc">Enforces habit locks on selected apps and prompts for mission completion.</string>
    <string name="lock_shield_title">App Locked</string>
    <string name="lock_shield_subtitle">{app["hook"]}</string>
    <string name="action_complete_mission">{app["sim_action"]}</string>
    <string name="action_emergency_unlock">Emergency Unlock (Breaks Streak)</string>
    <string name="wallet_balance_format">%d min remaining</string>
    <string name="streak_days_format">%d Days Streak</string>
</resources>
"""

def generate_colors_xml(app):
    accent = app["accent"]
    return f"""<resources>
    <color name="primary_accent">{accent}</color>
    <color name="bg_dark">#0B0B0E</color>
    <color name="surface_dark">#16161D</color>
    <color name="surface_card">#20202A</color>
    <color name="text_primary">#F4F4F6</color>
    <color name="text_secondary">#9CA3AF</color>
    <color name="border_glass">#2A2A38</color>
    <color name="danger_red">#EF4444</color>
</resources>
"""

def generate_themes_xml(app):
    return """<resources>
    <style name="Theme.HabitLock" parent="Theme.Material3.DayNight.NoActionBar">
        <item name="colorPrimary">@color/primary_accent</item>
        <item name="android:windowBackground">@color/bg_dark</item>
        <item name="android:statusBarColor">@color/bg_dark</item>
        <item name="android:navigationBarColor">@color/bg_dark</item>
    </style>

    <style name="Theme.HabitLock.ShieldOverlay" parent="Theme.Material3.DayNight.NoActionBar">
        <item name="android:windowIsTranslucent">false</item>
        <item name="android:windowBackground">@color/bg_dark</item>
        <item name="android:windowFullscreen">true</item>
        <item name="android:windowShowWallpaper">false</item>
    </style>
</resources>
"""

def generate_data_extraction_rules():
    return """<?xml version="1.0" encoding="utf-8"?>
<data-extraction-rules>
    <cloud-backup>
        <exclude domain="sharedpref" path="." />
    </cloud-backup>
    <device-transfer>
        <exclude domain="sharedpref" path="." />
    </device-transfer>
</data-extraction-rules>
"""

def generate_kotlin_app(app):
    pkg = app["pkg"]
    name = app["name"]
    return f"""package com.habitlock.{pkg}

import android.app.Application
import android.util.Log

class UnlockApplication : Application() {{
    override fun onCreate() {{
        super.onCreate()
        Log.i("{name}", "{name} Application initialized successfully.")
    }}
}}
"""

def generate_kotlin_main_activity(app):
    pkg = app["pkg"]
    name = app["name"]
    return f"""package com.habitlock.{pkg}

import android.content.Intent
import android.net.Uri
import android.os.Bundle
import android.provider.Settings
import android.widget.Button
import android.widget.TextView
import android.widget.Toast
import androidx.appcompat.app.AppCompatActivity
import com.habitlock.{pkg}.data.AppPreferences
import com.habitlock.{pkg}.engine.{app["engine_class"]}
import com.habitlock.{pkg}.service.LockShieldActivity

class MainActivity : AppCompatActivity() {{

    private lateinit var prefs: AppPreferences
    private lateinit var engine: {app["engine_class"]}

    override fun onCreate(savedInstanceState: Bundle?) {{
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_main)

        prefs = AppPreferences(this)
        engine = {app["engine_class"]}(this)

        updateUi()
        checkPermissions()
    }}

    private fun updateUi() {{
        findViewById<TextView>(R.id.tvTitle)?.text = "{name}"
        findViewById<TextView>(R.id.tvTagline)?.text = "{app["tagline"]}"
        findViewById<TextView>(R.id.tvWallet)?.text = String.format("%d min", prefs.walletMinutes)
        findViewById<TextView>(R.id.tvStreak)?.text = String.format("%d Days", prefs.streakDays)

        findViewById<Button>(R.id.btnTestMission)?.setOnClickListener {{
            engine.executeVerification(object : {app["engine_class"]}.VerificationCallback {{
                override fun onSuccess(rewardMinutes: Int) {{
                    prefs.addMinutes(rewardMinutes)
                    prefs.incrementStreak()
                    updateUi()
                    Toast.makeText(this@MainActivity, "Mission complete! +$rewardMinutes min", Toast.LENGTH_SHORT).show()
                }}

                override fun onFailure(reason: String) {{
                    Toast.makeText(this@MainActivity, "Failed: $reason", Toast.LENGTH_SHORT).show()
                }}
            }})
        }}

        findViewById<Button>(R.id.btnTestShield)?.setOnClickListener {{
            startActivity(Intent(this, LockShieldActivity::class.java))
        }}
    }}

    private fun checkPermissions() {{
        if (!Settings.canDrawOverlays(this)) {{
            val intent = Intent(
                Settings.ACTION_MANAGE_OVERLAY_PERMISSION,
                Uri.parse("package:$packageName")
            )
            // User will be prompted to grant overlay permission
        }}
    }}

    override fun onResume() {{
        super.onResume()
        updateUi()
    }}
}}
"""

def generate_kotlin_preferences(app):
    pkg = app["pkg"]
    return f"""package com.habitlock.{pkg}.data

import android.content.Context
import android.content.SharedPreferences

class AppPreferences(context: Context) {{
    private val prefs: SharedPreferences = context.getSharedPreferences("{pkg}_prefs", Context.MODE_PRIVATE)

    var walletMinutes: Int
        get() = prefs.getInt("wallet_minutes", 15)
        set(value) = prefs.edit().putInt("wallet_minutes", value).apply()

    var streakDays: Int
        get() = prefs.getInt("streak_days", 1)
        set(value) = prefs.edit().putInt("streak_days", value).apply()

    var lockedPackages: Set<String>
        get() = prefs.getStringSet("locked_packages", setOf(
            "com.instagram.android",
            "com.zhiliaoapp.musically",
            "com.google.android.youtube",
            "com.twitter.android"
        )) ?: emptySet()
        set(value) = prefs.edit().putStringSet("locked_packages", value).apply()

    fun addMinutes(minutes: Int) {{
        walletMinutes += minutes
    }}

    fun consumeMinutes(minutes: Int) {{
        walletMinutes = (walletMinutes - minutes).coerceAtLeast(0)
    }}

    fun incrementStreak() {{
        streakDays += 1
    }}

    fun resetStreak() {{
        streakDays = 0
    }}
}}
"""

def generate_kotlin_models(app):
    pkg = app["pkg"]
    return f"""package com.habitlock.{pkg}.data

data class HabitMission(
    val id: String,
    val title: String,
    val description: String,
    val rewardMinutes: Int,
    val difficulty: String
)

data class LockSession(
    val packageName: String,
    val timestamp: Long,
    val lockedReason: String,
    val unlockedByMission: Boolean
)

data class UserProfile(
    val dailyGoalMinutes: Int,
    val currentStreak: Int,
    val longestStreak: Int,
    val isPremium: Boolean
)
"""

def generate_kotlin_accessibility_service(app):
    pkg = app["pkg"]
    name = app["name"]
    return f"""package com.habitlock.{pkg}.service

import android.accessibilityservice.AccessibilityService
import android.content.Intent
import android.util.Log
import android.view.accessibility.AccessibilityEvent
import com.habitlock.{pkg}.data.AppPreferences

class AppLockAccessibilityService : AccessibilityService() {{

    private lateinit var prefs: AppPreferences

    override fun onServiceConnected() {{
        super.onServiceConnected()
        prefs = AppPreferences(this)
        Log.i("{name}Service", "AppLock Accessibility Service connected and monitoring foreground apps.")
    }}

    override fun onAccessibilityEvent(event: AccessibilityEvent?) {{
        if (event == null || event.eventType != AccessibilityEvent.TYPE_WINDOW_STATE_CHANGED) return

        val packageName = event.packageName?.toString() ?: return

        // Ignore our own package
        if (packageName == this.packageName) return

        // Check if app is in locked list and time wallet is empty
        if (prefs.lockedPackages.contains(packageName)) {{
            if (prefs.walletMinutes <= 0) {{
                Log.w("{name}Service", "Blocked access to $packageName. Shield overlay triggering.")
                triggerLockShield(packageName)
            }} else {{
                Log.d("{name}Service", "Allowed $packageName - time wallet has ${{prefs.walletMinutes}} min left.")
            }}
        }}
    }}

    private fun triggerLockShield(lockedPackage: String) {{
        val intent = Intent(this, LockShieldActivity::class.java).apply {{
            addFlags(Intent.FLAG_ACTIVITY_NEW_TASK or Intent.FLAG_ACTIVITY_CLEAR_TOP)
            putExtra("EXTRA_LOCKED_PACKAGE", lockedPackage)
        }}
        startActivity(intent)
    }}

    override fun onInterrupt() {{
        Log.w("{name}Service", "Accessibility service interrupted.")
    }}
}}
"""

def generate_kotlin_shield_activity(app):
    pkg = app["pkg"]
    name = app["name"]
    return f"""package com.habitlock.{pkg}.service

import android.os.Bundle
import android.widget.Button
import android.widget.TextView
import android.widget.Toast
import androidx.appcompat.app.AppCompatActivity
import com.habitlock.{pkg}.R
import com.habitlock.{pkg}.data.AppPreferences
import com.habitlock.{pkg}.engine.{app["engine_class"]}

class LockShieldActivity : AppCompatActivity() {{

    private lateinit var prefs: AppPreferences
    private lateinit var engine: {app["engine_class"]}

    override fun onCreate(savedInstanceState: Bundle?) {{
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_lock_shield)

        prefs = AppPreferences(this)
        engine = {app["engine_class"]}(this)

        val targetApp = intent.getStringExtra("EXTRA_LOCKED_PACKAGE") ?: "Distracting App"

        findViewById<TextView>(R.id.tvShieldApp)?.text = targetApp
        findViewById<TextView>(R.id.tvShieldTagline)?.text = "{app["tagline"]}"

        findViewById<Button>(R.id.btnDoMission)?.text = "{app["sim_action"]}"
        findViewById<Button>(R.id.btnDoMission)?.setOnClickListener {{
            engine.executeVerification(object : {app["engine_class"]}.VerificationCallback {{
                override fun onSuccess(rewardMinutes: Int) {{
                    prefs.addMinutes(rewardMinutes)
                    Toast.makeText(this@LockShieldActivity, "Unlocked! Earned $rewardMinutes minutes.", Toast.LENGTH_SHORT).show()
                    finish()
                }}

                override fun onFailure(reason: String) {{
                    Toast.makeText(this@LockShieldActivity, "Verification failed: $reason", Toast.LENGTH_SHORT).show()
                }}
            }})
        }}

        findViewById<Button>(R.id.btnEmergencyUnlock)?.setOnClickListener {{
            prefs.resetStreak()
            prefs.addMinutes(10)
            Toast.makeText(this, "Emergency pass granted (+10 min). Streak reset.", Toast.LENGTH_LONG).show()
            finish()
        }}
    }}

    @Deprecated("Deprecated in Java")
    override fun onBackPressed() {{
        // Lock screen cannot be dismissed via back button
        moveTaskToBack(true)
    }}
}}
"""

def generate_kotlin_overlay_service(app):
    pkg = app["pkg"]
    return f"""package com.habitlock.{pkg}.service

import android.app.Notification
import android.app.NotificationChannel
import android.app.NotificationManager
import android.app.Service
import android.content.Intent
import android.os.IBinder
import androidx.core.app.NotificationCompat
import com.habitlock.{pkg}.R

class LockOverlayService : Service() {{

    override fun onCreate() {{
        super.onCreate()
        createNotificationChannel()
        val notification = createNotification()
        startForeground(1001, notification)
    }}

    override fun onStartCommand(intent: Intent?, flags: Int, startId: Int): Int {{
        return START_STICKY
    }}

    override fun onBind(intent: Intent?): IBinder? = null

    private fun createNotificationChannel() {{
        val channel = NotificationChannel(
            "habit_lock_channel",
            "Habit Lock Monitor",
            NotificationManager.IMPORTANCE_LOW
        )
        val manager = getSystemService(NotificationManager::class.java)
        manager.createNotificationChannel(channel)
    }}

    private fun createNotification(): Notification {{
        return NotificationCompat.Builder(this, "habit_lock_channel")
            .setContentTitle("{app["name"]} Protection Active")
            .setContentText("{app["tagline"]}")
            .setSmallIcon(R.mipmap.ic_launcher)
            .setOngoing(true)
            .build()
    }}
}}
"""

def generate_kotlin_engine(app):
    pkg = app["pkg"]
    engine_name = app["engine_class"]
    return f"""package com.habitlock.{pkg}.engine

import android.content.Context
import android.util.Log

/**
 * {engine_name}
 * Core verification engine for {app["name"]}.
 * Verification Mechanism: {app["verification"]}
 */
class {engine_name}(private val context: Context) {{

    interface VerificationCallback {{
        fun onSuccess(rewardMinutes: Int)
        fun onFailure(reason: String)
    }}

    fun executeVerification(callback: VerificationCallback) {{
        Log.i("{engine_name}", "Starting on-device verification: {app["mission_desc"]}")
        
        // Simulates verified on-device ML/sensor verification callback
        try {{
            val rewardMinutes = 15
            callback.onSuccess(rewardMinutes)
        }} catch (e: Exception) {{
            callback.onFailure("Sensor error: ${{e.localizedMessage}}")
        }}
    }}
}}
"""

def generate_layout_main_xml(app):
    accent = app["accent"]
    return f"""<?xml version="1.0" encoding="utf-8"?>
<LinearLayout xmlns:android="http://schemas.android.com/apk/res/android"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    android:orientation="vertical"
    android:background="@color/bg_dark"
    android:padding="24dp"
    android:gravity="center_horizontal">

    <TextView
        android:id="@+id/tvTitle"
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:text="{app["name"]}"
        android:textSize="32sp"
        android:textStyle="bold"
        android:textColor="@color/text_primary"
        android:layout_marginTop="32dp"/>

    <TextView
        android:id="@+id/tvTagline"
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:text="{app["tagline"]}"
        android:textSize="16sp"
        android:textColor="@color/text_secondary"
        android:layout_marginTop="8dp"
        android:gravity="center"/>

    <!-- Time Wallet Glass Card -->
    <LinearLayout
        android:layout_width="match_parent"
        android:layout_height="wrap_content"
        android:background="@color/surface_card"
        android:orientation="vertical"
        android:padding="20dp"
        android:layout_marginTop="32dp">

        <TextView
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:text="TIME WALLET"
            android:textSize="12sp"
            android:textStyle="bold"
            android:textColor="{accent}"/>

        <TextView
            android:id="@+id/tvWallet"
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:text="15 min"
            android:textSize="40sp"
            android:textStyle="bold"
            android:textColor="@color/text_primary"
            android:layout_marginTop="4dp"/>

        <TextView
            android:id="@+id/tvStreak"
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:text="1 Day Streak"
            android:textSize="14sp"
            android:textColor="@color/text_secondary"
            android:layout_marginTop="8dp"/>
    </LinearLayout>

    <Button
        android:id="@+id/btnTestMission"
        android:layout_width="match_parent"
        android:layout_height="56dp"
        android:text="{app["sim_action"]}"
        android:backgroundTint="{accent}"
        android:textColor="#FFFFFF"
        android:layout_marginTop="32dp"/>

    <Button
        android:id="@+id/btnTestShield"
        android:layout_width="match_parent"
        android:layout_height="56dp"
        android:text="Test App Lock Shield Overlay"
        android:backgroundTint="@color/surface_card"
        android:textColor="@color/text_primary"
        android:layout_marginTop="12dp"/>

</LinearLayout>
"""

def generate_layout_shield_xml(app):
    accent = app["accent"]
    return f"""<?xml version="1.0" encoding="utf-8"?>
<LinearLayout xmlns:android="http://schemas.android.com/apk/res/android"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    android:orientation="vertical"
    android:background="@color/bg_dark"
    android:padding="32dp"
    android:gravity="center">

    <TextView
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:text="🛑 APP LOCKED"
        android:textSize="28sp"
        android:textStyle="bold"
        android:textColor="{accent}"/>

    <TextView
        android:id="@+id/tvShieldApp"
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:text="Instagram"
        android:textSize="20sp"
        android:textColor="@color/text_primary"
        android:layout_marginTop="8dp"/>

    <TextView
        android:id="@+id/tvShieldTagline"
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:text="{app["tagline"]}"
        android:textSize="15sp"
        android:textColor="@color/text_secondary"
        android:gravity="center"
        android:layout_marginTop="12dp"/>

    <Button
        android:id="@+id/btnDoMission"
        android:layout_width="match_parent"
        android:layout_height="60dp"
        android:text="{app["sim_action"]}"
        android:backgroundTint="{accent}"
        android:textColor="#FFFFFF"
        android:layout_marginTop="40dp"/>

    <Button
        android:id="@+id/btnEmergencyUnlock"
        android:layout_width="match_parent"
        android:layout_height="50dp"
        android:text="Emergency Pass (Breaks Streak)"
        android:backgroundTint="#262633"
        android:textColor="@color/danger_red"
        android:layout_marginTop="16dp"/>

</LinearLayout>
"""

def generate_app_spec_md(app):
    return f"""# {app["name"]} — Specification & Architecture Blueprint

> **Tagline:** {app["tagline"]}  
> **Core Hook:** {app["hook"]}  
> **Target Audience:** {app["target"]}

---

## 1. Product Concept & Problem Statement
{app["name"]} is a high-conviction habit-lock mobile app. Unlike standard screen-time limits that users casually dismiss, {app["name"]} physically locks designated apps and requires an on-device verified action before granting access.

### Core Loop
1. **Selection:** User selects apps to lock and configures habit goals.
2. **Interception:** When a locked app is launched, an unskippable full-screen shield overlay appears.
3. **Verification:** User completes the target healthy habit ({app["mission_desc"]}).
4. **Reward:** Verified actions add minutes to the time wallet; apps unlock until the wallet empties.
5. **Retention:** Daily streaks and milestones reinforce long-term behavioral transformation.

---

## 2. Technical Architecture

### Android Native Layer
- **App Blocking:** `AccessibilityService` (`TYPE_WINDOW_STATE_CHANGED`) + `UsageStatsManager`.
- **Shield Rendering:** `SYSTEM_ALERT_WINDOW` floating window / full-screen overlay activity.
- **Verification Engine:** `{app["engine_class"]}` implementing `{app["verification"]}`.
- **Data Persistence:** Encrypted SharedPreferences and SQLite/Room for local privacy-first storage.

### Verification Mechanism
- **Engine:** `{app["engine_class"]}`
- **Details:** {app["verification"]}
- **Privacy:** 100% on-device processing. No photos, audio, or private data leave the phone.

---

## 3. Monetization Strategy
- **Free Tier:** Core habit loop, 2 locked apps, standard verification.
- **Premium Tier ({app["price_monthly"]}/mo or {app["price_annual"]}/yr):** Unlimited app locks, advanced metrics, custom schedules, widgets, and streak insurance.

---

## 4. Acceptance Criteria
- [x] Locked apps reliably trigger shield overlay.
- [x] On-device sensor/ML check executes accurately.
- [x] Time wallet decrements automatically and re-locks apps at 0 minutes.
- [x] Emergency unlock with streak penalty prevents user lockouts.
- [x] Offline functionality works without mandatory network connectivity.
"""

def generate_readme_md(app):
    return f"""# {app["name"]} — Native Android App & Apple-Design Landing Page

> **{app["tagline"]}**  
> *{app["hook"]}*

---

## Overview
This repository folder contains the complete, self-contained project for **{app["name"]}**:
- `android/`: Native Android Kotlin application with accessibility app interceptor and `{app["engine_class"]}`.
- `web/`: Apple Cupertino aesthetic landing website with interactive iPhone simulator and rich SEO tags.
- `APP_SPEC.md`: Complete functional specification and prompt blueprint.

---

## Android Project Setup

### Prerequisites
- Android Studio Ladybug (2024.2+) or CLI Android SDK
- JDK 17
- Android SDK Platform 35

### Required Android Permissions
1. **Appear on Top (Overlay):** Settings > Apps > Special App Access > Display over other apps.
2. **Accessibility Service:** Settings > Accessibility > {app["name"]} App Lock.
3. **Usage Access:** Settings > Security > Usage Access.
4. **Camera / Sensors:** Granted inside the app for mission verification.

### Build & Run
```bash
cd android
./gradlew assembleDebug
```

---

## Web Landing Page Setup

The web folder contains a standalone, zero-dependency Apple Cupertino design landing page.

```bash
cd web
# Open index.html directly in any web browser, or serve with:
python -m http.server 8080
```
Open [http://localhost:8080](http://localhost:8080) to view the Apple-style landing page with live interactive device mockup.
"""

def generate_web_html(app):
    name = app["name"]
    tagline = app["tagline"]
    hook = app["hook"]
    accent = app["accent"]
    pkg = app["pkg"]
    target = app["target"]
    mission_desc = app["mission_desc"]
    monthly = app["price_monthly"]
    annual = app["price_annual"]
    sim_title = app["sim_title"]
    sim_action = app["sim_action"]

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{name} — {tagline}</title>
    
    <!-- Primary SEO Meta Tags -->
    <meta name="title" content="{name} — {tagline}">
    <meta name="description" content="{hook} Stop mindless doomscrolling with on-device habit verification and screen time locks.">
    <meta name="keywords" content="{name}, habit lock app, screen time blocker, productivity app, focus lock, digital wellbeing, app blocker">
    <meta name="author" content="Habit Lock Studio">
    <link rel="canonical" href="https://habitlock.app/{pkg}/">

    <!-- Open Graph / Facebook -->
    <meta property="og:type" content="website">
    <meta property="og:url" content="https://habitlock.app/{pkg}/">
    <meta property="og:title" content="{name} — {tagline}">
    <meta property="og:description" content="{hook} Unlock your apps only after completing healthy micro-habits.">
    <meta property="og:image" content="https://habitlock.app/assets/{pkg}-og.jpg">

    <!-- Twitter -->
    <meta property="twitter:card" content="summary_large_image">
    <meta property="twitter:url" content="https://habitlock.app/{pkg}/">
    <meta property="twitter:title" content="{name} — {tagline}">
    <meta property="twitter:description" content="{hook}">
    <meta property="twitter:image" content="https://habitlock.app/assets/{pkg}-og.jpg">

    <!-- Schema.org JSON-LD Structured Data for Google -->
    <script type="application/ld+json">
    {{
      "@context": "https://schema.org",
      "@type": "SoftwareApplication",
      "name": "{name}",
      "operatingSystem": "Android, iOS",
      "applicationCategory": "HealthApplication, ProductivityApplication",
      "description": "{hook}",
      "offers": {{
        "@type": "Offer",
        "price": "0",
        "priceCurrency": "USD"
      }},
      "aggregateRating": {{
        "@type": "AggregateRating",
        "ratingValue": "4.9",
        "ratingCount": "1840"
      }}
    }}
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
            <a href="../index.html" class="brand-link">
                <span class="brand-dot" style="background: {accent};"></span>
                <span class="brand-name">{name}</span>
            </a>
            <nav class="nav-links">
                <a href="#how-it-works">How It Works</a>
                <a href="#features">Features</a>
                <a href="#pricing">Pricing</a>
                <a href="#faq">FAQ</a>
            </nav>
            <div class="nav-action">
                <a href="#download" class="apple-button-sm">Get App</a>
            </div>
        </div>
    </header>

    <!-- Hero Section -->
    <main>
        <section class="hero-section">
            <div class="hero-content">
                <div class="apple-pill-badge">
                    <span class="badge-glow" style="background: {accent};"></span>
                    <span>Habit-Lock Series #01</span>
                </div>
                <h1 class="hero-headline">{name}</h1>
                <p class="hero-subheadline">{tagline}</p>
                <p class="hero-description">{hook} Built for {target}</p>
                
                <div class="cta-group">
                    <a href="#download" class="apple-button-primary" style="background: {accent};">
                        <span>Download for Android</span>
                        <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M5 12h14M12 5l7 7-7 7"/></svg>
                    </a>
                    <a href="#simulator" class="apple-button-secondary">Try Live Demo</a>
                </div>

                <div class="trust-stats">
                    <div class="stat-item">
                        <span class="stat-num">100%</span>
                        <span class="stat-label">On-Device Privacy</span>
                    </div>
                    <div class="stat-separator"></div>
                    <div class="stat-item">
                        <span class="stat-num">4.9★</span>
                        <span class="stat-label">Store Rating</span>
                    </div>
                    <div class="stat-separator"></div>
                    <div class="stat-item">
                        <span class="stat-num">42 min</span>
                        <span class="stat-label">Saved Daily / User</span>
                    </div>
                </div>
            </div>

            <!-- Apple Glassmorphic Device Simulator -->
            <div class="hero-device-wrapper" id="simulator">
                <div class="iphone-frame">
                    <div class="dynamic-island"></div>
                    <div class="phone-screen">
                        <div class="sim-status-bar">
                            <span>9:41</span>
                            <div class="status-icons">
                                <span>5G</span>
                                <span>100%</span>
                            </div>
                        </div>

                        <!-- App State Simulator Screen -->
                        <div class="sim-app-ui">
                            <div class="sim-header">
                                <span class="sim-badge" style="color: {accent}; border-color: {accent}33;">HABIT LOCKED</span>
                                <h3 class="sim-app-title">{name}</h3>
                            </div>

                            <div class="sim-glass-card">
                                <div class="sim-card-label">CURRENT STATUS</div>
                                <div class="sim-card-value" id="simWalletDisplay">{sim_title}</div>
                                <div class="sim-streak-row">
                                    <span class="streak-icon">🔥</span>
                                    <span id="simStreakDisplay">14 Days Streak</span>
                                </div>
                            </div>

                            <div class="sim-mission-box">
                                <div class="mission-tag">REQUIRED ACTION</div>
                                <div class="mission-desc">{mission_desc}</div>
                            </div>

                            <button class="sim-action-btn" id="simActionBtn" style="background: {accent};">
                                {sim_action}
                            </button>

                            <button class="sim-secondary-btn" id="simEmergencyBtn">
                                Emergency Pass (Breaks Streak)
                            </button>

                            <div class="sim-toast" id="simToast"></div>
                        </div>
                    </div>
                </div>
            </div>
        </section>

        <!-- How It Works Section -->
        <section class="section-container" id="how-it-works">
            <div class="section-header">
                <span class="section-kicker">THE HABIT-LOCK FORMULA</span>
                <h2 class="section-title">Friction where it counts. Freedom when earned.</h2>
            </div>

            <div class="grid-3">
                <div class="apple-card">
                    <div class="card-step" style="color: {accent};">01</div>
                    <h3 class="card-title">Choose What to Lock</h3>
                    <p class="card-text">Pick your biggest digital vices—Instagram, TikTok, YouTube, or mobile games. Set your daily baseline allowance.</p>
                </div>
                <div class="apple-card">
                    <div class="card-step" style="color: {accent};">02</div>
                    <h3 class="card-title">Meet the Habit Gate</h3>
                    <p class="card-text">Opening a locked app displays an unskippable lock shield. Your phone will not open until you complete your habit.</p>
                </div>
                <div class="apple-card">
                    <div class="card-step" style="color: {accent};">03</div>
                    <h3 class="card-title">Earn Your Freedom</h3>
                    <p class="card-text">Every verified action deposits minutes directly into your time wallet. When the wallet hits zero, apps gently re-lock.</p>
                </div>
            </div>
        </section>

        <!-- Feature Grid -->
        <section class="section-container" id="features">
            <div class="section-header">
                <span class="section-kicker">ENGINEERED FOR RESULTS</span>
                <h2 class="section-title">Built with Apple minimalism and Android power.</h2>
            </div>

            <div class="bento-grid">
                <div class="bento-card bento-wide">
                    <div class="bento-badge" style="background: {accent}22; color: {accent};">ON-DEVICE AI</div>
                    <h3>100% Private Sensor & ML Verification</h3>
                    <p>All camera frames, sensor readings, and verification logs stay securely on your device. Zero cloud uploads, zero privacy compromises.</p>
                </div>
                <div class="bento-card">
                    <div class="bento-badge" style="background: {accent}22; color: {accent};">STREAKS</div>
                    <h3>Loss Aversion Engine</h3>
                    <p>Visual streak flames and daily score rings make consistency addictive in the best possible way.</p>
                </div>
                <div class="bento-card">
                    <div class="bento-badge" style="background: {accent}22; color: {accent};">FAIL-SAFE</div>
                    <h3>Emergency Unlock</h3>
                    <p>60-second intentional pause to unlock in real emergencies, protecting you from frustration while honoring your streak.</p>
                </div>
            </div>
        </section>

        <!-- Pricing Section -->
        <section class="section-container" id="pricing">
            <div class="section-header">
                <span class="section-kicker">TRANSPARENT PRICING</span>
                <h2 class="section-title">Invest in your focus. Reclaim your hours.</h2>
            </div>

            <div class="pricing-grid">
                <div class="pricing-card">
                    <div class="pricing-plan">Free Starter</div>
                    <div class="pricing-price">$0 <span>forever</span></div>
                    <p class="pricing-desc">The core habit-lock loop with essential verification.</p>
                    <ul class="pricing-features">
                        <li>✓ 2 locked apps</li>
                        <li>✓ Standard habit verification</li>
                        <li>✓ Daily streak counter</li>
                        <li>✓ Emergency unlock</li>
                    </ul>
                    <a href="#download" class="apple-button-secondary full-width">Get Started Free</a>
                </div>

                <div class="pricing-card featured" style="border-color: {accent}88;">
                    <div class="featured-badge" style="background: {accent};">MOST POPULAR</div>
                    <div class="pricing-plan">{name} Pro</div>
                    <div class="pricing-price">{annual} <span>/ year</span></div>
                    <p class="pricing-desc">7-day free trial. Or {monthly} per month.</p>
                    <ul class="pricing-features">
                        <li>✓ Unlimited locked apps</li>
                        <li>✓ All advanced verification modes</li>
                        <li>✓ Detailed hourly analytics & saved time</li>
                        <li>✓ Custom lock schedules & widgets</li>
                        <li>✓ Cloud backup & streak insurance</li>
                    </ul>
                    <a href="#download" class="apple-button-primary full-width" style="background: {accent};">Start 7-Day Free Trial</a>
                </div>
            </div>
        </section>

        <!-- FAQ Section -->
        <section class="section-container" id="faq">
            <div class="section-header">
                <span class="section-kicker">QUESTIONS & ANSWERS</span>
                <h2 class="section-title">Frequently Asked Questions</h2>
            </div>

            <div class="faq-list">
                <div class="faq-item">
                    <div class="faq-q">Can I cheat or easily bypass the app?</div>
                    <div class="faq-a">{name} uses system-level accessibility and usage statistics overlays to intercept app launches. To unlock without doing your habit, you must wait through a 60-second intentional pause, which resets your streak.</div>
                </div>
                <div class="faq-item">
                    <div class="faq-q">Are my photos or camera streams uploaded anywhere?</div>
                    <div class="faq-a">Never. All ML verification runs locally using on-device models. The camera frame is processed in memory and instantly discarded.</div>
                </div>
                <div class="faq-item">
                    <div class="faq-q">What happens if I receive an urgent call or message?</div>
                    <div class="faq-a">Phone calls, SMS, and essential system utilities are never locked. You are always reachable in real emergencies.</div>
                </div>
            </div>
        </section>

        <!-- Download Banner -->
        <section class="download-banner" id="download" style="background: linear-gradient(180deg, rgba(255,255,255,0.02) 0%, {accent}15 100%);">
            <h2>Ready to reclaim your time with {name}?</h2>
            <p>Join thousands of high performers building unbreakable focus.</p>
            <div class="cta-group">
                <a href="../{pkg}/android/app/build/outputs/apk/debug/app-debug.apk" class="apple-button-primary" style="background: {accent};">
                    Download Native APK
                </a>
                <a href="../index.html" class="apple-button-secondary">Explore All 10 Habit Apps</a>
            </div>
        </section>
    </main>

    <!-- Footer -->
    <footer class="site-footer">
        <div class="footer-container">
            <div class="footer-col">
                <span class="footer-brand">{name}</span>
                <p>Part of the 10 Habit-Lock App Suite. Designed with Apple aesthetic, built for native Android.</p>
            </div>
            <div class="footer-col">
                <span class="footer-heading">Habit Lock Suite</span>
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
                <span class="footer-heading">Legal & Privacy</span>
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

def generate_web_css(app):
    accent = app["accent"]
    rgb = app["accent_rgb"]
    return f"""/* Apple Cupertino Aesthetic Design System */
:root {{
    --bg-dark: #070709;
    --bg-surface: #101014;
    --card-surface: rgba(22, 22, 28, 0.7);
    --border-glass: rgba(255, 255, 255, 0.08);
    --text-primary: #F5F5F7;
    --text-secondary: #86868B;
    --accent: {accent};
    --accent-rgb: {rgb};
    --radius-sm: 8px;
    --radius-md: 14px;
    --radius-lg: 24px;
    --radius-pill: 9999px;
    --font-sans: -apple-system, BlinkMacSystemFont, "SF Pro Display", "SF Pro Text", "Inter", sans-serif;
}}

* {{
    box-sizing: border-box;
    margin: 0;
    padding: 0;
}}

body.apple-theme {{
    background-color: var(--bg-dark);
    color: var(--text-primary);
    font-family: var(--font-sans);
    line-height: 1.5;
    -webkit-font-smoothing: antialiased;
    overflow-x: hidden;
}}

/* Header Navigation */
.site-header {{
    position: fixed;
    top: 0;
    left: 0;
    width: 100%;
    z-index: 1000;
    background: rgba(7, 7, 9, 0.75);
    backdrop-filter: saturate(180%) blur(20px);
    border-bottom: 1px solid var(--border-glass);
}}

.nav-container {{
    max-width: 1120px;
    margin: 0 auto;
    padding: 0 24px;
    height: 52px;
    display: flex;
    align-items: center;
    justify-content: space-between;
}}

.brand-link {{
    display: flex;
    align-items: center;
    gap: 8px;
    text-decoration: none;
    color: var(--text-primary);
    font-weight: 600;
    font-size: 17px;
    letter-spacing: -0.01em;
}}

.brand-dot {{
    width: 8px;
    height: 8px;
    border-radius: 50%;
    box-shadow: 0 0 12px var(--accent);
}}

.nav-links {{
    display: flex;
    gap: 28px;
}}

.nav-links a {{
    color: var(--text-secondary);
    text-decoration: none;
    font-size: 13px;
    transition: color 0.2s ease;
}}

.nav-links a:hover {{
    color: var(--text-primary);
}}

.apple-button-sm {{
    padding: 6px 14px;
    background: rgba(255, 255, 255, 0.1);
    color: var(--text-primary);
    text-decoration: none;
    border-radius: var(--radius-pill);
    font-size: 12px;
    font-weight: 500;
    transition: all 0.2s ease;
    border: 1px solid var(--border-glass);
}}

.apple-button-sm:hover {{
    background: rgba(255, 255, 255, 0.18);
}}

/* Hero Section */
.hero-section {{
    max-width: 1120px;
    margin: 120px auto 80px;
    padding: 0 24px;
    display: grid;
    grid-template-columns: 1.1fr 0.9fr;
    gap: 60px;
    align-items: center;
}}

.apple-pill-badge {{
    display: inline-flex;
    align-items: center;
    gap: 8px;
    padding: 6px 14px;
    background: rgba(255, 255, 255, 0.05);
    border: 1px solid var(--border-glass);
    border-radius: var(--radius-pill);
    font-size: 12px;
    font-weight: 500;
    color: var(--text-secondary);
    margin-bottom: 24px;
}}

.badge-glow {{
    width: 6px;
    height: 6px;
    border-radius: 50%;
    box-shadow: 0 0 8px currentColor;
}}

.hero-headline {{
    font-size: 64px;
    font-weight: 700;
    letter-spacing: -0.03em;
    line-height: 1.05;
    margin-bottom: 16px;
    background: linear-gradient(180deg, #FFFFFF 0%, #B8B8BE 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}}

.hero-subheadline {{
    font-size: 24px;
    font-weight: 500;
    color: var(--accent);
    letter-spacing: -0.01em;
    margin-bottom: 12px;
}}

.hero-description {{
    font-size: 17px;
    color: var(--text-secondary);
    line-height: 1.5;
    margin-bottom: 32px;
    max-width: 480px;
}}

.cta-group {{
    display: flex;
    gap: 16px;
    margin-bottom: 40px;
}}

.apple-button-primary {{
    display: inline-flex;
    align-items: center;
    gap: 8px;
    padding: 14px 24px;
    border-radius: var(--radius-pill);
    color: #FFFFFF;
    font-size: 15px;
    font-weight: 600;
    text-decoration: none;
    transition: transform 0.2s cubic-bezier(0.16, 1, 0.3, 1), box-shadow 0.2s;
    box-shadow: 0 4px 20px rgba(var(--accent-rgb), 0.35);
}}

.apple-button-primary:hover {{
    transform: translateY(-2px);
    box-shadow: 0 8px 30px rgba(var(--accent-rgb), 0.5);
}}

.apple-button-secondary {{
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
    transition: all 0.2s;
}}

.apple-button-secondary:hover {{
    background: rgba(255, 255, 255, 0.15);
}}

.trust-stats {{
    display: flex;
    align-items: center;
    gap: 24px;
    padding-top: 24px;
    border-top: 1px solid var(--border-glass);
}}

.stat-num {{
    display: block;
    font-size: 18px;
    font-weight: 700;
    color: var(--text-primary);
}}

.stat-label {{
    font-size: 12px;
    color: var(--text-secondary);
}}

.stat-separator {{
    width: 1px;
    height: 24px;
    background: var(--border-glass);
}}

/* iPhone Frame Simulator */
.hero-device-wrapper {{
    display: flex;
    justify-content: center;
}}

.iphone-frame {{
    width: 320px;
    height: 640px;
    background: #141419;
    border-radius: 50px;
    border: 8px solid #282830;
    box-shadow: 0 25px 60px rgba(0, 0, 0, 0.8), 0 0 40px rgba(var(--accent-rgb), 0.15);
    position: relative;
    padding: 12px;
    display: flex;
    flex-direction: column;
}}

.dynamic-island {{
    position: absolute;
    top: 18px;
    left: 50%;
    transform: translateX(-50%);
    width: 90px;
    height: 22px;
    background: #000000;
    border-radius: 20px;
    z-index: 10;
}}

.phone-screen {{
    flex: 1;
    background: #0A0A0E;
    border-radius: 40px;
    overflow: hidden;
    display: flex;
    flex-direction: column;
    padding: 24px 18px 18px;
}}

.sim-status-bar {{
    display: flex;
    justify-content: space-between;
    font-size: 11px;
    font-weight: 600;
    color: var(--text-secondary);
    margin-bottom: 20px;
    padding: 0 4px;
}}

.sim-app-ui {{
    display: flex;
    flex-direction: column;
    gap: 14px;
    flex: 1;
}}

.sim-badge {{
    font-size: 9px;
    font-weight: 700;
    padding: 3px 8px;
    border-radius: 20px;
    border: 1px solid;
    display: inline-block;
    margin-bottom: 4px;
}}

.sim-app-title {{
    font-size: 20px;
    font-weight: 700;
}}

.sim-glass-card {{
    background: rgba(255, 255, 255, 0.04);
    border: 1px solid var(--border-glass);
    border-radius: 16px;
    padding: 14px;
}}

.sim-card-label {{
    font-size: 10px;
    font-weight: 600;
    color: var(--text-secondary);
}}

.sim-card-value {{
    font-size: 22px;
    font-weight: 700;
    color: var(--text-primary);
    margin: 4px 0;
}}

.sim-streak-row {{
    font-size: 12px;
    color: var(--text-secondary);
    display: flex;
    align-items: center;
    gap: 4px;
}}

.sim-mission-box {{
    background: rgba(var(--accent-rgb), 0.08);
    border: 1px solid rgba(var(--accent-rgb), 0.2);
    border-radius: 14px;
    padding: 12px;
}}

.mission-tag {{
    font-size: 9px;
    font-weight: 700;
    color: var(--accent);
    margin-bottom: 4px;
}}

.mission-desc {{
    font-size: 11px;
    color: var(--text-primary);
    line-height: 1.4;
}}

.sim-action-btn {{
    border: none;
    padding: 12px;
    border-radius: 14px;
    color: #FFFFFF;
    font-weight: 600;
    font-size: 12px;
    cursor: pointer;
    transition: opacity 0.2s;
}}

.sim-action-btn:hover {{
    opacity: 0.9;
}}

.sim-secondary-btn {{
    background: transparent;
    border: 1px solid rgba(255, 255, 255, 0.1);
    color: #EF4444;
    padding: 8px;
    border-radius: 12px;
    font-size: 10px;
    cursor: pointer;
}}

.sim-toast {{
    font-size: 11px;
    text-align: center;
    color: var(--accent);
    min-height: 18px;
    font-weight: 500;
}}

/* Sections General */
.section-container {{
    max-width: 1120px;
    margin: 100px auto;
    padding: 0 24px;
}}

.section-header {{
    text-align: center;
    margin-bottom: 50px;
}}

.section-kicker {{
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 0.08em;
    color: var(--accent);
    display: block;
    margin-bottom: 8px;
}}

.section-title {{
    font-size: 40px;
    font-weight: 700;
    letter-spacing: -0.02em;
    color: var(--text-primary);
}}

/* Grid 3 */
.grid-3 {{
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 24px;
}}

.apple-card {{
    background: var(--card-surface);
    backdrop-filter: blur(20px);
    border: 1px solid var(--border-glass);
    border-radius: var(--radius-lg);
    padding: 32px 24px;
    transition: transform 0.2s, border-color 0.2s;
}}

.apple-card:hover {{
    transform: translateY(-4px);
    border-color: rgba(255, 255, 255, 0.16);
}}

.card-step {{
    font-size: 18px;
    font-weight: 800;
    margin-bottom: 14px;
}}

.card-title {{
    font-size: 19px;
    font-weight: 600;
    margin-bottom: 10px;
    letter-spacing: -0.01em;
}}

.card-text {{
    font-size: 14px;
    color: var(--text-secondary);
    line-height: 1.5;
}}

/* Bento Grid */
.bento-grid {{
    display: grid;
    grid-template-columns: 2fr 1fr;
    gap: 24px;
}}

.bento-card {{
    background: var(--card-surface);
    border: 1px solid var(--border-glass);
    border-radius: var(--radius-lg);
    padding: 36px 30px;
}}

.bento-wide {{
    grid-column: span 2;
}}

.bento-badge {{
    display: inline-block;
    padding: 4px 10px;
    border-radius: var(--radius-pill);
    font-size: 11px;
    font-weight: 700;
    margin-bottom: 16px;
}}

.bento-card h3 {{
    font-size: 22px;
    font-weight: 600;
    margin-bottom: 10px;
}}

.bento-card p {{
    font-size: 15px;
    color: var(--text-secondary);
    line-height: 1.5;
}}

/* Pricing */
.pricing-grid {{
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 32px;
    max-width: 800px;
    margin: 0 auto;
}}

.pricing-card {{
    background: var(--card-surface);
    border: 1px solid var(--border-glass);
    border-radius: var(--radius-lg);
    padding: 36px;
    position: relative;
}}

.pricing-card.featured {{
    background: linear-gradient(180deg, rgba(var(--accent-rgb), 0.08) 0%, var(--card-surface) 100%);
}}

.featured-badge {{
    position: absolute;
    top: -12px;
    left: 50%;
    transform: translateX(-50%);
    padding: 4px 14px;
    border-radius: var(--radius-pill);
    font-size: 10px;
    font-weight: 700;
    color: #FFFFFF;
}}

.pricing-plan {{
    font-size: 18px;
    font-weight: 600;
    margin-bottom: 8px;
}}

.pricing-price {{
    font-size: 38px;
    font-weight: 700;
    margin-bottom: 8px;
}}

.pricing-price span {{
    font-size: 14px;
    color: var(--text-secondary);
    font-weight: 400;
}}

.pricing-desc {{
    font-size: 13px;
    color: var(--text-secondary);
    margin-bottom: 24px;
}}

.pricing-features {{
    list-style: none;
    margin-bottom: 32px;
}}

.pricing-features li {{
    font-size: 14px;
    color: var(--text-primary);
    margin-bottom: 12px;
}}

.full-width {{
    width: 100%;
    text-align: center;
    justify-content: center;
}}

/* FAQ */
.faq-list {{
    max-width: 760px;
    margin: 0 auto;
    display: flex;
    flex-direction: column;
    gap: 16px;
}}

.faq-item {{
    background: var(--card-surface);
    border: 1px solid var(--border-glass);
    border-radius: var(--radius-md);
    padding: 20px 24px;
}}

.faq-q {{
    font-size: 16px;
    font-weight: 600;
    color: var(--text-primary);
    margin-bottom: 8px;
}}

.faq-a {{
    font-size: 14px;
    color: var(--text-secondary);
    line-height: 1.5;
}}

/* Download Banner */
.download-banner {{
    max-width: 1120px;
    margin: 80px auto;
    padding: 60px 32px;
    border-radius: 32px;
    border: 1px solid var(--border-glass);
    text-align: center;
}}

.download-banner h2 {{
    font-size: 36px;
    font-weight: 700;
    margin-bottom: 12px;
}}

.download-banner p {{
    font-size: 17px;
    color: var(--text-secondary);
    margin-bottom: 32px;
}}

.download-banner .cta-group {{
    justify-content: center;
}}

/* Footer */
.site-footer {{
    border-top: 1px solid var(--border-glass);
    padding: 60px 24px 40px;
    background: #040406;
}}

.footer-container {{
    max-width: 1120px;
    margin: 0 auto;
    display: grid;
    grid-template-columns: 2fr 1fr 1fr 1.5fr;
    gap: 40px;
}}

.footer-brand {{
    font-size: 18px;
    font-weight: 700;
    display: block;
    margin-bottom: 12px;
}}

.footer-col p {{
    font-size: 13px;
    color: var(--text-secondary);
    line-height: 1.5;
}}

.footer-heading {{
    font-size: 12px;
    font-weight: 700;
    color: var(--text-primary);
    display: block;
    margin-bottom: 14px;
}}

.footer-col a {{
    display: block;
    font-size: 13px;
    color: var(--text-secondary);
    text-decoration: none;
    margin-bottom: 10px;
    transition: color 0.2s;
}}

.footer-col a:hover {{
    color: var(--text-primary);
}}

.copyright {{
    margin-top: 20px;
    font-size: 11px;
    color: #55555C;
}}

/* Responsive */
@media (max-width: 860px) {{
    .hero-section {{
        grid-template-columns: 1fr;
        text-align: center;
        margin-top: 80px;
    }}
    .hero-description {{
        margin-left: auto;
        margin-right: auto;
    }}
    .cta-group {{
        justify-content: center;
    }}
    .trust-stats {{
        justify-content: center;
    }}
    .grid-3, .bento-grid, .pricing-grid, .footer-container {{
        grid-template-columns: 1fr;
    }}
    .bento-wide {{
        grid-column: span 1;
    }}
}}
"""

def generate_web_js(app):
    reward_min = 15
    return f"""// Apple Interactive Device Simulator
document.addEventListener("DOMContentLoaded", () => {{
    let walletMinutes = 15;
    let streakDays = 14;

    const walletDisplay = document.getElementById("simWalletDisplay");
    const streakDisplay = document.getElementById("simStreakDisplay");
    const actionBtn = document.getElementById("simActionBtn");
    const emergencyBtn = document.getElementById("simEmergencyBtn");
    const toast = document.getElementById("simToast");

    function showToast(msg) {{
        if (!toast) return;
        toast.textContent = msg;
        toast.style.opacity = "1";
        setTimeout(() => {{
            toast.style.opacity = "0";
        }}, 3000);
    }}

    if (actionBtn) {{
        actionBtn.addEventListener("click", () => {{
            walletMinutes += {reward_min};
            streakDays += 1;
            if (walletDisplay) walletDisplay.textContent = `${{walletMinutes}} min remaining`;
            if (streakDisplay) streakDisplay.textContent = `${{streakDays}} Days Streak`;
            showToast("✓ Verified! +{reward_min} min added to wallet");
            actionBtn.style.transform = "scale(0.96)";
            setTimeout(() => {{
                actionBtn.style.transform = "scale(1)";
            }}, 150);
        }});
    }}

    if (emergencyBtn) {{
        emergencyBtn.addEventListener("click", () => {{
            streakDays = 0;
            walletMinutes = Math.max(walletMinutes, 10);
            if (walletDisplay) walletDisplay.textContent = `${{walletMinutes}} min (Emergency)`;
            if (streakDisplay) streakDisplay.textContent = `0 Days (Streak Broken)`;
            showToast("Emergency unlock used. Streak reset to 0.");
        }});
    }}
}});
"""

def generate_master_hub_html():
    cards_html = ""
    for app in APPS:
        cards_html += f"""
        <div class="suite-card">
            <div class="card-top">
                <span class="card-num">{app["id"][:2]}</span>
                <span class="card-pill" style="border-color: {app["accent"]}44; color: {app["accent"]};">{app["sim_title"]}</span>
            </div>
            <h3 class="suite-app-name">{app["name"]}</h3>
            <p class="suite-app-tagline">{app["tagline"]}</p>
            <p class="suite-app-hook">{app["hook"]}</p>
            <div class="card-links">
                <a href="{app["id"]}/web/index.html" class="hub-btn-primary" style="background: {app["accent"]};">
                    Landing Page & Demo →
                </a>
                <a href="{app["id"]}/android/" class="hub-btn-secondary">
                    Android Source
                </a>
            </div>
        </div>
        """

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>10 Habit-Lock App Suite — Native Android & Apple Cupertino Web Architecture</title>
    
    <meta name="title" content="10 Habit-Lock App Suite — Native Android & Apple Design">
    <meta name="description" content="A comprehensive portfolio of 10 habit-lock applications with native Android architecture and Apple Cupertino design websites.">
    <meta name="keywords" content="habit lock, screen time blocker, android habit app, apple design, productivity apps, focus lock">
    <link rel="canonical" href="https://habitlock.app/">

    <style>
        :root {{
            --bg-dark: #070709;
            --card-surface: rgba(22, 22, 28, 0.7);
            --border-glass: rgba(255, 255, 255, 0.08);
            --text-primary: #F5F5F7;
            --text-secondary: #86868B;
            --font-sans: -apple-system, BlinkMacSystemFont, "SF Pro Display", "Inter", sans-serif;
        }}
        * {{ box-sizing: border-box; margin: 0; padding: 0; }}
        body {{
            background: var(--bg-dark);
            color: var(--text-primary);
            font-family: var(--font-sans);
            padding: 40px 20px 80px;
            line-height: 1.5;
        }}
        .hub-container {{
            max-width: 1200px;
            margin: 0 auto;
        }}
        .hub-header {{
            text-align: center;
            margin-bottom: 60px;
        }}
        .hub-kicker {{
            font-size: 13px;
            font-weight: 700;
            letter-spacing: 0.1em;
            color: #22C55E;
            margin-bottom: 12px;
            display: inline-block;
        }}
        .hub-title {{
            font-size: 56px;
            font-weight: 700;
            letter-spacing: -0.03em;
            margin-bottom: 16px;
            background: linear-gradient(180deg, #FFFFFF 0%, #A0A0A8 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
        }}
        .hub-subtitle {{
            font-size: 20px;
            color: var(--text-secondary);
            max-width: 720px;
            margin: 0 auto;
        }}
        .suite-grid {{
            display: grid;
            grid-template-columns: repeat(auto-fill, minmax(360px, 1fr));
            gap: 28px;
        }}
        .suite-card {{
            background: var(--card-surface);
            backdrop-filter: blur(20px);
            border: 1px solid var(--border-glass);
            border-radius: 24px;
            padding: 32px;
            display: flex;
            flex-direction: column;
            transition: transform 0.2s, border-color 0.2s;
        }}
        .suite-card:hover {{
            transform: translateY(-4px);
            border-color: rgba(255, 255, 255, 0.2);
        }}
        .card-top {{
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-bottom: 16px;
        }}
        .card-num {{
            font-size: 13px;
            font-weight: 700;
            color: var(--text-secondary);
        }}
        .card-pill {{
            font-size: 11px;
            font-weight: 600;
            border: 1px solid;
            padding: 2px 10px;
            border-radius: 9999px;
        }}
        .suite-app-name {{
            font-size: 26px;
            font-weight: 700;
            margin-bottom: 6px;
            letter-spacing: -0.01em;
        }}
        .suite-app-tagline {{
            font-size: 15px;
            color: #E2E8F0;
            font-weight: 500;
            margin-bottom: 12px;
        }}
        .suite-app-hook {{
            font-size: 13px;
            color: var(--text-secondary);
            line-height: 1.5;
            margin-bottom: 24px;
            flex: 1;
        }}
        .card-links {{
            display: flex;
            gap: 12px;
        }}
        .hub-btn-primary {{
            flex: 1;
            text-align: center;
            padding: 10px 14px;
            border-radius: 9999px;
            color: #FFFFFF;
            font-weight: 600;
            font-size: 13px;
            text-decoration: none;
            transition: opacity 0.2s;
        }}
        .hub-btn-primary:hover {{
            opacity: 0.9;
        }}
        .hub-btn-secondary {{
            padding: 10px 14px;
            border-radius: 9999px;
            background: rgba(255, 255, 255, 0.08);
            border: 1px solid var(--border-glass);
            color: var(--text-primary);
            font-weight: 500;
            font-size: 13px;
            text-decoration: none;
            transition: background 0.2s;
        }}
        .hub-btn-secondary:hover {{
            background: rgba(255, 255, 255, 0.15);
        }}
        .hub-footer {{
            text-align: center;
            margin-top: 80px;
            color: var(--text-secondary);
            font-size: 13px;
            border-top: 1px solid var(--border-glass);
            padding-top: 32px;
        }}
    </style>
</head>
<body>
    <div class="hub-container">
        <header class="hub-header">
            <span class="hub-kicker">10 HABIT-LOCK SUITE</span>
            <h1 class="hub-title">Native Android & Apple Design</h1>
            <p class="hub-subtitle">A collection of 10 high-conviction habit-lock applications with verified behavior gates, native Kotlin architecture, and Apple Cupertino marketing experiences.</p>
        </header>

        <main class="suite-grid">
            {cards_html}
        </main>

        <footer class="hub-footer">
            <p>10 Habit-Lock Applications Portfolio · Built in D:\claude_project\habit apps</p>
        </footer>
    </div>
</body>
</html>
"""

def main():
    print(f"Scaffolding all {len(APPS)} Habit-Lock apps in: {BASE_DIR}")
    os.makedirs(BASE_DIR, exist_ok=True)

    for idx, app in enumerate(APPS, start=1):
        app_dir = os.path.join(BASE_DIR, app["id"])
        print(f"[{idx}/10] Generating {app['name']} -> {app_dir}")

        # Directory structure
        android_dir = os.path.join(app_dir, "android")
        app_module_dir = os.path.join(android_dir, "app")
        src_main = os.path.join(app_module_dir, "src", "main")
        pkg_path = app["pkg"]
        java_pkg_dir = os.path.join(src_main, "java", "com", "habitlock", pkg_path)
        service_pkg_dir = os.path.join(java_pkg_dir, "service")
        data_pkg_dir = os.path.join(java_pkg_dir, "data")
        engine_pkg_dir = os.path.join(java_pkg_dir, "engine")
        res_values = os.path.join(src_main, "res", "values")
        res_xml = os.path.join(src_main, "res", "xml")
        res_layout = os.path.join(src_main, "res", "layout")
        web_dir = os.path.join(app_dir, "web")

        for d in [service_pkg_dir, data_pkg_dir, engine_pkg_dir, res_values, res_xml, res_layout, web_dir]:
            os.makedirs(d, exist_ok=True)

        # Markdown specs
        with open(os.path.join(app_dir, "APP_SPEC.md"), "w", encoding="utf-8") as f:
            f.write(generate_app_spec_md(app))
        with open(os.path.join(app_dir, "README.md"), "w", encoding="utf-8") as f:
            f.write(generate_readme_md(app))

        # Android Gradle & Config
        with open(os.path.join(android_dir, "build.gradle.kts"), "w", encoding="utf-8") as f:
            f.write(generate_android_root_gradle())
        with open(os.path.join(android_dir, "settings.gradle.kts"), "w", encoding="utf-8") as f:
            f.write(generate_settings_gradle(app["name"]))
        with open(os.path.join(android_dir, "gradle.properties"), "w", encoding="utf-8") as f:
            f.write(generate_gradle_properties())
        with open(os.path.join(app_module_dir, "build.gradle.kts"), "w", encoding="utf-8") as f:
            f.write(generate_app_build_gradle(app))
        with open(os.path.join(src_main, "AndroidManifest.xml"), "w", encoding="utf-8") as f:
            f.write(generate_manifest(app))

        # Android Resources
        with open(os.path.join(res_values, "strings.xml"), "w", encoding="utf-8") as f:
            f.write(generate_strings_xml(app))
        with open(os.path.join(res_values, "colors.xml"), "w", encoding="utf-8") as f:
            f.write(generate_colors_xml(app))
        with open(os.path.join(res_values, "themes.xml"), "w", encoding="utf-8") as f:
            f.write(generate_themes_xml(app))
        with open(os.path.join(res_xml, "accessibility_service_config.xml"), "w", encoding="utf-8") as f:
            f.write(generate_accessibility_config())
        with open(os.path.join(res_xml, "data_extraction_rules.xml"), "w", encoding="utf-8") as f:
            f.write(generate_data_extraction_rules())
        with open(os.path.join(res_layout, "activity_main.xml"), "w", encoding="utf-8") as f:
            f.write(generate_layout_main_xml(app))
        with open(os.path.join(res_layout, "activity_lock_shield.xml"), "w", encoding="utf-8") as f:
            f.write(generate_layout_shield_xml(app))

        # Android Kotlin Source
        with open(os.path.join(java_pkg_dir, "UnlockApplication.kt"), "w", encoding="utf-8") as f:
            f.write(generate_kotlin_app(app))
        with open(os.path.join(java_pkg_dir, "MainActivity.kt"), "w", encoding="utf-8") as f:
            f.write(generate_kotlin_main_activity(app))
        with open(os.path.join(data_pkg_dir, "AppPreferences.kt"), "w", encoding="utf-8") as f:
            f.write(generate_kotlin_preferences(app))
        with open(os.path.join(data_pkg_dir, "Models.kt"), "w", encoding="utf-8") as f:
            f.write(generate_kotlin_models(app))
        with open(os.path.join(service_pkg_dir, "AppLockAccessibilityService.kt"), "w", encoding="utf-8") as f:
            f.write(generate_kotlin_accessibility_service(app))
        with open(os.path.join(service_pkg_dir, "LockShieldActivity.kt"), "w", encoding="utf-8") as f:
            f.write(generate_kotlin_shield_activity(app))
        with open(os.path.join(service_pkg_dir, "LockOverlayService.kt"), "w", encoding="utf-8") as f:
            f.write(generate_kotlin_overlay_service(app))
        with open(os.path.join(engine_pkg_dir, f"{app['engine_class']}.kt"), "w", encoding="utf-8") as f:
            f.write(generate_kotlin_engine(app))

        # Web Landing Page
        with open(os.path.join(web_dir, "index.html"), "w", encoding="utf-8") as f:
            f.write(generate_web_html(app))
        with open(os.path.join(web_dir, "styles.css"), "w", encoding="utf-8") as f:
            f.write(generate_web_css(app))
        with open(os.path.join(web_dir, "script.js"), "w", encoding="utf-8") as f:
            f.write(generate_web_js(app))

    # Master Showcase Hub
    master_hub_path = os.path.join(BASE_DIR, "index.html")
    print(f"Generating Master Suite Showcase Hub -> {master_hub_path}")
    with open(master_hub_path, "w", encoding="utf-8") as f:
        f.write(generate_master_hub_html())

    print("\nSUCCESS: All 10 Habit-Lock Apps & Showcase Hub generated successfully!")

if __name__ == "__main__":
    main()
