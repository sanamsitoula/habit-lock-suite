import os

BASE = r"D:\claude_project\habit apps\01_unlock"
ANDROID_DIR = os.path.join(BASE, "android")
APP_SRC = os.path.join(ANDROID_DIR, "app", "src", "main")
JAVA_DIR = os.path.join(APP_SRC, "java", "com", "habitlock", "unlock")

def write_file(rel_path, content):
    full_path = os.path.join(BASE, rel_path)
    os.makedirs(os.path.dirname(full_path), exist_ok=True)
    with open(full_path, "w", encoding="utf-8") as f:
        f.write(content.strip() + "\n")
    print(f"Generated: {rel_path}")

# ==========================================
# 1. DATA: Models.kt
# ==========================================
models_code = """package com.habitlock.unlock.data

enum class MissionType(val id: String, val displayName: String, val defaultRewardMinutes: Int) {
    SQUATS("squats", "Squats", 15),
    PUSHUPS("pushups", "Push-ups", 15),
    WALK("walk", "500 Steps", 10),
    READ("read", "Focused Reading", 10),
    BREATHE("breathe", "Guided Breathing", 5);

    companion object {
        fun fromId(id: String): MissionType = values().firstOrNull { it.id == id } ?: SQUATS
    }
}

data class Mission(
    val type: MissionType,
    val title: String,
    val subtitle: String,
    val rewardMinutes: Int,
    val requirementText: String,
    val difficulty: String,
    val iconName: String
)

data class MissionRecord(
    val id: Long = System.currentTimeMillis(),
    val timestamp: Long = System.currentTimeMillis(),
    val missionType: String,
    val repsOrSteps: Int,
    val minutesEarned: Int
)

data class LockedApp(
    val packageName: String,
    val appName: String,
    val isLocked: Boolean = true
)

data class DailyUsageStat(
    val date: String,
    val screenMinutes: Int,
    val minutesEarned: Int,
    val missionsCompleted: Int,
    val underGoal: Boolean
)

data class TimeWallet(
    val balanceMinutes: Int,
    val dailyGoalMinutes: Int,
    val freeAllowanceMinutes: Int,
    val streakDays: Int
)
"""
write_file("android/app/src/main/java/com/habitlock/unlock/data/Models.kt", models_code)

# ==========================================
# 2. DATA: UnlockDatabaseHelper.kt
# ==========================================
database_helper_code = """package com.habitlock.unlock.data

import android.content.ContentValues
import android.content.Context
import android.database.sqlite.SQLiteDatabase
import android.database.sqlite.SQLiteOpenHelper
import java.text.SimpleDateFormat
import java.util.Date
import java.util.Locale

class UnlockDatabaseHelper(context: Context) : SQLiteOpenHelper(context, DATABASE_NAME, null, DATABASE_VERSION) {

    companion object {
        const val DATABASE_NAME = "unlock_habits.db"
        const val DATABASE_VERSION = 1

        const val TABLE_MISSIONS = "missions_completed"
        const val TABLE_LEDGER = "wallet_ledger"
        const val TABLE_USAGE = "daily_usage"
        const val TABLE_LOCKED_APPS = "locked_apps"
    }

    override fun onCreate(db: SQLiteDatabase) {
        db.execSQL(\"\"\"
            CREATE TABLE $TABLE_MISSIONS (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp INTEGER,
                mission_type TEXT,
                reps_or_steps INTEGER,
                minutes_earned INTEGER
            )
        \"\"\".trimIndent())

        db.execSQL(\"\"\"
            CREATE TABLE $TABLE_LEDGER (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp INTEGER,
                transaction_type TEXT,
                minutes INTEGER,
                reason TEXT
            )
        \"\"\".trimIndent())

        db.execSQL(\"\"\"
            CREATE TABLE $TABLE_USAGE (
                date TEXT PRIMARY KEY,
                screen_minutes INTEGER,
                minutes_earned INTEGER,
                missions_completed INTEGER,
                under_goal INTEGER
            )
        \"\"\".trimIndent())

        db.execSQL(\"\"\"
            CREATE TABLE $TABLE_LOCKED_APPS (
                package_name TEXT PRIMARY KEY,
                app_name TEXT,
                is_locked INTEGER
            )
        \"\"\".trimIndent())

        // Seed default popular distracting apps
        insertDefaultApps(db)
    }

    private fun insertDefaultApps(db: SQLiteDatabase) {
        val defaultApps = listOf(
            Triple("com.instagram.android", "Instagram", 1),
            Triple("com.zhiliaoapp.musically", "TikTok", 1),
            Triple("com.google.android.youtube", "YouTube", 1),
            Triple("com.twitter.android", "X (Twitter)", 1),
            Triple("com.snapchat.android", "Snapchat", 1),
            Triple("com.reddit.frontpage", "Reddit", 1)
        )
        for (app in defaultApps) {
            val cv = ContentValues().apply {
                put("package_name", app.first)
                put("app_name", app.second)
                put("is_locked", app.third)
            }
            db.insertWithOnConflict(TABLE_LOCKED_APPS, null, cv, SQLiteDatabase.CONFLICT_IGNORE)
        }
    }

    override fun onUpgrade(db: SQLiteDatabase, oldVersion: Int, newVersion: Int) {
        db.execSQL("DROP TABLE IF EXISTS $TABLE_MISSIONS")
        db.execSQL("DROP TABLE IF EXISTS $TABLE_LEDGER")
        db.execSQL("DROP TABLE IF EXISTS $TABLE_USAGE")
        db.execSQL("DROP TABLE IF EXISTS $TABLE_LOCKED_APPS")
        onCreate(db)
    }

    fun recordCompletedMission(missionType: String, repsOrSteps: Int, minutesEarned: Int): Long {
        val db = writableDatabase
        val cv = ContentValues().apply {
            put("timestamp", System.currentTimeMillis())
            put("mission_type", missionType)
            put("reps_or_steps", repsOrSteps)
            put("minutes_earned", minutesEarned)
        }
        val id = db.insert(TABLE_MISSIONS, null, cv)
        recordLedger("EARNED", minutesEarned, "Completed $missionType")
        db.close()
        return id
    }

    fun recordLedger(type: String, minutes: Int, reason: String) {
        val db = writableDatabase
        val cv = ContentValues().apply {
            put("timestamp", System.currentTimeMillis())
            put("transaction_type", type)
            put("minutes", minutes)
            put("reason", reason)
        }
        db.insert(TABLE_LEDGER, null, cv)
        db.close()
    }

    fun getTodayMissionsCount(): Int {
        val db = readableDatabase
        val startOfDay = getStartOfDayTimestamp()
        val cursor = db.rawQuery(
            "SELECT COUNT(*) FROM $TABLE_MISSIONS WHERE timestamp >= ?",
            arrayOf(startOfDay.toString())
        )
        var count = 0
        if (cursor.moveToFirst()) {
            count = cursor.getInt(0)
        }
        cursor.close()
        db.close()
        return count
    }

    fun getTodayMinutesEarned(): Int {
        val db = readableDatabase
        val startOfDay = getStartOfDayTimestamp()
        val cursor = db.rawQuery(
            "SELECT SUM(minutes_earned) FROM $TABLE_MISSIONS WHERE timestamp >= ?",
            arrayOf(startOfDay.toString())
        )
        var total = 0
        if (cursor.moveToFirst()) {
            total = cursor.getInt(0)
        }
        cursor.close()
        db.close()
        return total
    }

    fun getRecentMissions(limit: Int = 10): List<MissionRecord> {
        val list = mutableListOf<MissionRecord>()
        val db = readableDatabase
        val cursor = db.rawQuery(
            "SELECT id, timestamp, mission_type, reps_or_steps, minutes_earned FROM $TABLE_MISSIONS ORDER BY timestamp DESC LIMIT ?",
            arrayOf(limit.toString())
        )
        while (cursor.moveToNext()) {
            list.add(
                MissionRecord(
                    id = cursor.getLong(0),
                    timestamp = cursor.getLong(1),
                    missionType = cursor.getString(2),
                    repsOrSteps = cursor.getInt(3),
                    minutesEarned = cursor.getInt(4)
                )
            )
        }
        cursor.close()
        db.close()
        return list
    }

    fun getLockedApps(): List<LockedApp> {
        val list = mutableListOf<LockedApp>()
        val db = readableDatabase
        val cursor = db.rawQuery("SELECT package_name, app_name, is_locked FROM $TABLE_LOCKED_APPS", null)
        while (cursor.moveToNext()) {
            list.add(
                LockedApp(
                    packageName = cursor.getString(0),
                    appName = cursor.getString(1),
                    isLocked = cursor.getInt(2) == 1
                )
            )
        }
        cursor.close()
        db.close()
        return list
    }

    fun setAppLocked(packageName: String, appName: String, isLocked: Boolean) {
        val db = writableDatabase
        val cv = ContentValues().apply {
            put("package_name", packageName)
            put("app_name", appName)
            put("is_locked", if (isLocked) 1 else 0)
        }
        db.insertWithOnConflict(TABLE_LOCKED_APPS, null, cv, SQLiteDatabase.CONFLICT_REPLACE)
        db.close()
    }

    fun isAppLocked(packageName: String): Boolean {
        val db = readableDatabase
        val cursor = db.rawQuery(
            "SELECT is_locked FROM $TABLE_LOCKED_APPS WHERE package_name = ?",
            arrayOf(packageName)
        )
        var locked = false
        if (cursor.moveToFirst()) {
            locked = cursor.getInt(0) == 1
        }
        cursor.close()
        db.close()
        return locked
    }

    private fun getStartOfDayTimestamp(): Long {
        val cal = java.util.Calendar.getInstance()
        cal.set(java.util.Calendar.HOUR_OF_DAY, 0)
        cal.set(java.util.Calendar.MINUTE, 0)
        cal.set(java.util.Calendar.SECOND, 0)
        cal.set(java.util.Calendar.MILLISECOND, 0)
        return cal.timeInMillis
    }
}
"""
write_file("android/app/src/main/java/com/habitlock/unlock/data/UnlockDatabaseHelper.kt", database_helper_code)

# ==========================================
# 3. DATA: AppPreferences.kt
# ==========================================
preferences_code = """package com.habitlock.unlock.data

import android.content.Context
import android.content.SharedPreferences
import java.text.SimpleDateFormat
import java.util.Date
import java.util.Locale

class AppPreferences(context: Context) {

    private val prefs: SharedPreferences = context.getSharedPreferences("unlock_prefs", Context.MODE_PRIVATE)

    companion object {
        private const val KEY_WALLET_MINUTES = "key_wallet_minutes"
        private const val KEY_STREAK_DAYS = "key_streak_days"
        private const val KEY_DAILY_GOAL = "key_daily_goal_minutes"
        private const val KEY_FREE_ALLOWANCE = "key_free_allowance_minutes"
        private const val KEY_ONBOARDING_DONE = "key_onboarding_done"
        private const val KEY_PRO_USER = "key_is_pro_user"
        private const val KEY_EMERGENCY_COUNT = "key_emergency_count"
        private const val KEY_EMERGENCY_DATE = "key_emergency_date"
        private const val KEY_SCHEDULE_ENABLED = "key_schedule_enabled"
        private const val KEY_SCHEDULE_START = "key_schedule_start"
        private const val KEY_SCHEDULE_END = "key_schedule_end"
    }

    var walletMinutes: Int
        get() = prefs.getInt(KEY_WALLET_MINUTES, 15)
        set(value) = prefs.edit().putInt(KEY_WALLET_MINUTES, value.coerceAtLeast(0)).apply()

    var streakDays: Int
        get() = prefs.getInt(KEY_STREAK_DAYS, 3)
        set(value) = prefs.edit().putInt(KEY_STREAK_DAYS, value).apply()

    var dailyGoalMinutes: Int
        get() = prefs.getInt(KEY_DAILY_GOAL, 60)
        set(value) = prefs.edit().putInt(KEY_DAILY_GOAL, value).apply()

    var freeAllowanceMinutes: Int
        get() = prefs.getInt(KEY_FREE_ALLOWANCE, 15)
        set(value) = prefs.edit().putInt(KEY_FREE_ALLOWANCE, value).apply()

    var isOnboardingDone: Boolean
        get() = prefs.getBoolean(KEY_ONBOARDING_DONE, false)
        set(value) = prefs.edit().putBoolean(KEY_ONBOARDING_DONE, value).apply()

    var isProUser: Boolean
        get() = prefs.getBoolean(KEY_PRO_USER, false)
        set(value) = prefs.edit().putBoolean(KEY_PRO_USER, value).apply()

    var isScheduleEnabled: Boolean
        get() = prefs.getBoolean(KEY_SCHEDULE_ENABLED, true)
        set(value) = prefs.edit().putBoolean(KEY_SCHEDULE_ENABLED, value).apply()

    var scheduleStartHour: Int
        get() = prefs.getInt(KEY_SCHEDULE_START, 9)
        set(value) = prefs.edit().putInt(KEY_SCHEDULE_START, value).apply()

    var scheduleEndHour: Int
        get() = prefs.getInt(KEY_SCHEDULE_END, 23)
        set(value) = prefs.edit().putInt(KEY_SCHEDULE_END, value).apply()

    fun addMinutes(minutes: Int) {
        walletMinutes += minutes
    }

    fun consumeMinute(): Boolean {
        return if (walletMinutes > 0) {
            walletMinutes--
            true
        } else {
            false
        }
    }

    fun incrementStreak() {
        streakDays++
    }

    fun breakStreak() {
        streakDays = 0
    }

    fun canUseEmergencyUnlock(): Boolean {
        val today = SimpleDateFormat("yyyyMMdd", Locale.getDefault()).format(Date())
        val savedDate = prefs.getString(KEY_EMERGENCY_DATE, "")
        val count = if (today == savedDate) prefs.getInt(KEY_EMERGENCY_COUNT, 0) else 0
        return count < 2
    }

    fun recordEmergencyUnlock() {
        val today = SimpleDateFormat("yyyyMMdd", Locale.getDefault()).format(Date())
        val savedDate = prefs.getString(KEY_EMERGENCY_DATE, "")
        val count = if (today == savedDate) prefs.getInt(KEY_EMERGENCY_COUNT, 0) else 0
        prefs.edit()
            .putString(KEY_EMERGENCY_DATE, today)
            .putInt(KEY_EMERGENCY_COUNT, count + 1)
            .apply()
        breakStreak()
    }
}
"""
write_file("android/app/src/main/java/com/habitlock/unlock/data/AppPreferences.kt", preferences_code)

# ==========================================
# 4. ENGINE: PoseMissionDetector.kt (ML Kit)
# ==========================================
pose_detector_code = """package com.habitlock.unlock.engine

import android.content.Context
import android.graphics.PointF
import com.google.mlkit.vision.common.InputImage
import com.google.mlkit.vision.pose.Pose
import com.google.mlkit.vision.pose.PoseDetection
import com.google.mlkit.vision.pose.PoseDetector
import com.google.mlkit.vision.pose.PoseLandmark
import com.google.mlkit.vision.pose.accurate.AccuratePoseDetectorOptions
import kotlin.math.abs
import kotlin.math.atan2

/**
 * PoseMissionDetector
 * On-device camera pose detection for Squats (20 reps) and Push-ups (10 reps).
 * Uses Google ML Kit Pose Detection.
 */
class PoseMissionDetector(private val context: Context) {

    interface FormListener {
        fun onRepCounted(currentReps: Int, targetReps: Int)
        fun onFeedback(tip: String)
        fun onPoseDetected(pose: Pose)
        fun onMissionComplete(rewardMinutes: Int)
    }

    private var detector: PoseDetector
    private var isSquatMode = true
    private var targetReps = 20
    private var repCount = 0

    // Squat State Machine: 0 = STANDING, 1 = SQUATTING
    private var squatState = 0

    // Pushup State Machine: 0 = UP, 1 = DOWN
    private var pushupState = 0

    init {
        val options = AccuratePoseDetectorOptions.Builder()
            .setDetectorMode(AccuratePoseDetectorOptions.STREAM_MODE)
            .build()
        detector = PoseDetection.getClient(options)
    }

    fun setMission(isSquat: Boolean, target: Int) {
        this.isSquatMode = isSquat
        this.targetReps = target
        this.repCount = 0
        this.squatState = 0
        this.pushupState = 0
    }

    fun processImage(image: InputImage, listener: FormListener) {
        detector.process(image)
            .addOnSuccessListener { pose ->
                listener.onPoseDetected(pose)
                if (isSquatMode) {
                    analyzeSquat(pose, listener)
                } else {
                    analyzePushup(pose, listener)
                }
            }
            .addOnFailureListener {
                listener.onFeedback("Align camera with full body")
            }
    }

    private fun analyzeSquat(pose: Pose, listener: FormListener) {
        val leftHip = pose.getPoseLandmark(PoseLandmark.LEFT_HIP)
        val leftKnee = pose.getPoseLandmark(PoseLandmark.LEFT_KNEE)
        val leftAnkle = pose.getPoseLandmark(PoseLandmark.LEFT_ANKLE)

        val rightHip = pose.getPoseLandmark(PoseLandmark.RIGHT_HIP)
        val rightKnee = pose.getPoseLandmark(PoseLandmark.RIGHT_KNEE)
        val rightAnkle = pose.getPoseLandmark(PoseLandmark.RIGHT_ANKLE)

        val hip = leftHip ?: rightHip
        val knee = leftKnee ?: rightKnee
        val ankle = leftAnkle ?: rightAnkle

        if (hip == null || knee == null || ankle == null) {
            listener.onFeedback("Step back so hips and knees are visible")
            return
        }

        if (hip.inFrameLikelihood < 0.65f || knee.inFrameLikelihood < 0.65f) {
            listener.onFeedback("Step back into camera frame")
            return
        }

        val kneeAngle = calculateAngle(hip.position, knee.position, ankle.position)

        // Squat logic: Knee bends < 100 degrees = deep squat. Straightens > 160 degrees = standing.
        if (kneeAngle < 100f && squatState == 0) {
            squatState = 1
            listener.onFeedback("Great depth! Now rise up.")
        } else if (kneeAngle > 160f && squatState == 1) {
            squatState = 0
            repCount++
            listener.onRepCounted(repCount, targetReps)
            listener.onFeedback("Rep $repCount complete! Good form.")

            if (repCount >= targetReps) {
                listener.onMissionComplete(15)
            }
        } else if (squatState == 0) {
            listener.onFeedback("Squat lower until thighs are parallel")
        }
    }

    private fun analyzePushup(pose: Pose, listener: FormListener) {
        val leftShoulder = pose.getPoseLandmark(PoseLandmark.LEFT_SHOULDER)
        val leftElbow = pose.getPoseLandmark(PoseLandmark.LEFT_ELBOW)
        val leftWrist = pose.getPoseLandmark(PoseLandmark.LEFT_WRIST)

        val shoulder = leftShoulder ?: pose.getPoseLandmark(PoseLandmark.RIGHT_SHOULDER)
        val elbow = leftElbow ?: pose.getPoseLandmark(PoseLandmark.RIGHT_ELBOW)
        val wrist = leftWrist ?: pose.getPoseLandmark(PoseLandmark.RIGHT_WRIST)

        if (shoulder == null || elbow == null || wrist == null) {
            listener.onFeedback("Position phone to see upper body")
            return
        }

        val elbowAngle = calculateAngle(shoulder.position, elbow.position, wrist.position)

        // Pushup logic: Elbow angle < 90 degrees = bottom. Elbow angle > 155 degrees = top plank.
        if (elbowAngle < 95f && pushupState == 0) {
            pushupState = 1
            listener.onFeedback("Chest down! Now push up.")
        } else if (elbowAngle > 155f && pushupState == 1) {
            pushupState = 0
            repCount++
            listener.onRepCounted(repCount, targetReps)
            listener.onFeedback("Rep $repCount counted!")

            if (repCount >= targetReps) {
                listener.onMissionComplete(15)
            }
        }
    }

    private fun calculateAngle(first: PointF, mid: PointF, last: PointF): Double {
        var angle = Math.toDegrees(
            (atan2(last.y - mid.y, last.x - mid.x) - atan2(first.y - mid.y, first.x - mid.x)).toDouble()
        )
        angle = abs(angle)
        if (angle > 180) {
            angle = 360.0 - angle
        }
        return angle
    }

    fun close() {
        detector.close()
    }
}
"""
write_file("android/app/src/main/java/com/habitlock/unlock/engine/PoseMissionDetector.kt", pose_detector_code)

# ==========================================
# 5. ENGINE: PoseOverlayView.kt
# ==========================================
pose_overlay_code = """package com.habitlock.unlock.engine

import android.content.Context
import android.graphics.Canvas
import android.graphics.Color
import android.graphics.Paint
import android.util.AttributeSet
import android.view.View
import com.google.mlkit.vision.pose.Pose
import com.google.mlkit.vision.pose.PoseLandmark

/**
 * PoseOverlayView
 * Hardware-accelerated Canvas View that draws skeletal lines and joint nodes
 * over CameraX preview in vibrant electric green (#22C55E).
 */
class PoseOverlayView @JvmOverloads constructor(
    context: Context,
    attrs: AttributeSet? = null,
    defStyleAttr: Int = 0
) : View(context, attrs, defStyleAttr) {

    private var currentPose: Pose? = null
    private var imageWidth = 480f
    private var imageHeight = 640f

    private val jointPaint = Paint().apply {
        color = Color.parseColor("#22C55E")
        style = Paint.Style.FILL
        isAntiAlias = true
    }

    private val bonePaint = Paint().apply {
        color = Color.parseColor("#86EFAC")
        style = Paint.Style.STROKE
        strokeWidth = 8f
        isAntiAlias = true
    }

    private val glowPaint = Paint().apply {
        color = Color.parseColor("#4422C55E")
        style = Paint.Style.FILL
        isAntiAlias = true
    }

    fun setPose(pose: Pose, imgW: Int, imgH: Int) {
        currentPose = pose
        imageWidth = imgW.toFloat()
        imageHeight = imgH.toFloat()
        postInvalidate()
    }

    override fun onDraw(canvas: Canvas) {
        super.onDraw(canvas)
        val pose = currentPose ?: return

        val scaleX = width.toFloat() / imageWidth
        val scaleY = height.toFloat() / imageHeight

        // Draw connections
        drawBone(canvas, pose, PoseLandmark.LEFT_SHOULDER, PoseLandmark.RIGHT_SHOULDER, scaleX, scaleY)
        drawBone(canvas, pose, PoseLandmark.LEFT_SHOULDER, PoseLandmark.LEFT_ELBOW, scaleX, scaleY)
        drawBone(canvas, pose, PoseLandmark.LEFT_ELBOW, PoseLandmark.LEFT_WRIST, scaleX, scaleY)
        drawBone(canvas, pose, PoseLandmark.RIGHT_SHOULDER, PoseLandmark.RIGHT_ELBOW, scaleX, scaleY)
        drawBone(canvas, pose, PoseLandmark.RIGHT_ELBOW, PoseLandmark.RIGHT_WRIST, scaleX, scaleY)

        drawBone(canvas, pose, PoseLandmark.LEFT_SHOULDER, PoseLandmark.LEFT_HIP, scaleX, scaleY)
        drawBone(canvas, pose, PoseLandmark.RIGHT_SHOULDER, PoseLandmark.RIGHT_HIP, scaleX, scaleY)
        drawBone(canvas, pose, PoseLandmark.LEFT_HIP, PoseLandmark.RIGHT_HIP, scaleX, scaleY)

        drawBone(canvas, pose, PoseLandmark.LEFT_HIP, PoseLandmark.LEFT_KNEE, scaleX, scaleY)
        drawBone(canvas, pose, PoseLandmark.LEFT_KNEE, PoseLandmark.LEFT_ANKLE, scaleX, scaleY)
        drawBone(canvas, pose, PoseLandmark.RIGHT_HIP, PoseLandmark.RIGHT_KNEE, scaleX, scaleY)
        drawBone(canvas, pose, PoseLandmark.RIGHT_KNEE, PoseLandmark.RIGHT_ANKLE, scaleX, scaleY)

        // Draw joint nodes
        for (landmark in pose.allPoseLandmarks) {
            if (landmark.inFrameLikelihood > 0.6f) {
                val cx = landmark.position.x * scaleX
                val cy = landmark.position.y * scaleY
                canvas.drawCircle(cx, cy, 18f, glowPaint)
                canvas.drawCircle(cx, cy, 10f, jointPaint)
            }
        }
    }

    private fun drawBone(canvas: Canvas, pose: Pose, startType: Int, endType: Int, sx: Float, sy: Float) {
        val start = pose.getPoseLandmark(startType)
        val end = pose.getPoseLandmark(endType)
        if (start != null && end != null && start.inFrameLikelihood > 0.5f && end.inFrameLikelihood > 0.5f) {
            canvas.drawLine(
                start.position.x * sx,
                start.position.y * sy,
                end.position.x * sx,
                end.position.y * sy,
                bonePaint
            )
        }
    }
}
"""
write_file("android/app/src/main/java/com/habitlock/unlock/engine/PoseOverlayView.kt", pose_overlay_code)

# ==========================================
# 6. ENGINE: PedometerSensorEngine.kt
# ==========================================
pedometer_code = """package com.habitlock.unlock.engine

import android.content.Context
import android.hardware.Sensor
import android.hardware.SensorEvent
import android.hardware.SensorEventListener
import android.hardware.SensorManager

class PedometerSensorEngine(context: Context) : SensorEventListener {

    interface StepListener {
        fun onStepUpdate(currentSteps: Int, targetSteps: Int)
        fun onGoalReached(rewardMinutes: Int)
    }

    private val sensorManager = context.getSystemService(Context.SENSOR_SERVICE) as SensorManager
    private val stepSensor = sensorManager.getDefaultSensor(Sensor.TYPE_STEP_COUNTER)
        ?: sensorManager.getDefaultSensor(Sensor.TYPE_STEP_DETECTOR)

    private var initialSteps = -1
    private var sessionSteps = 0
    private var targetSteps = 500
    private var listener: StepListener? = null

    fun startListening(target: Int = 500, stepListener: StepListener) {
        this.targetSteps = target
        this.listener = stepListener
        this.sessionSteps = 0
        this.initialSteps = -1
        stepSensor?.let {
            sensorManager.registerListener(this, it, SensorManager.SENSOR_DELAY_UI)
        }
    }

    fun stopListening() {
        sensorManager.unregisterListener(this)
    }

    override fun onSensorChanged(event: SensorEvent?) {
        event ?: return
        if (event.sensor.type == Sensor.TYPE_STEP_COUNTER) {
            val totalSteps = event.values[0].toInt()
            if (initialSteps < 0) {
                initialSteps = totalSteps
            }
            sessionSteps = totalSteps - initialSteps
        } else if (event.sensor.type == Sensor.TYPE_STEP_DETECTOR) {
            sessionSteps++
        }

        listener?.onStepUpdate(sessionSteps, targetSteps)
        if (sessionSteps >= targetSteps) {
            listener?.onGoalReached(10)
            stopListening()
        }
    }

    override fun onAccuracyChanged(sensor: Sensor?, accuracy: Int) {}
}
"""
write_file("android/app/src/main/java/com/habitlock/unlock/engine/PedometerSensorEngine.kt", pedometer_code)

# ==========================================
# 7. ENGINE: FaceDownSensorEngine.kt
# ==========================================
facedown_code = """package com.habitlock.unlock.engine

import android.content.Context
import android.hardware.Sensor
import android.hardware.SensorEvent
import android.hardware.SensorEventListener
import android.hardware.SensorManager
import kotlin.math.abs

/**
 * FaceDownSensorEngine
 * Detects whether the phone is resting face down or still on a desk
 * to verify 5 minutes of focused reading/study.
 */
class FaceDownSensorEngine(context: Context) : SensorEventListener {

    interface StillnessListener {
        fun onStillnessStateChanged(isStillOrFaceDown: Boolean)
    }

    private val sensorManager = context.getSystemService(Context.SENSOR_SERVICE) as SensorManager
    private val accelerometer = sensorManager.getDefaultSensor(Sensor.TYPE_ACCELEROMETER)
    private var listener: StillnessListener? = null

    fun start(l: StillnessListener) {
        listener = l
        accelerometer?.let {
            sensorManager.registerListener(this, it, SensorManager.SENSOR_DELAY_NORMAL)
        }
    }

    fun stop() {
        sensorManager.unregisterListener(this)
    }

    override fun onSensorChanged(event: SensorEvent?) {
        event ?: return
        val z = event.values[2]
        val x = event.values[0]
        val y = event.values[1]

        // Phone is face down when z < -8.0 m/s^2, or lying flat on desk when abs(z) > 8.0 and x,y near zero
        val isFaceDown = z < -7.5f
        val isRestingFlat = abs(z) > 8.0f && abs(x) < 2.5f && abs(y) < 2.5f
        listener?.onStillnessStateChanged(isFaceDown || isRestingFlat)
    }

    override fun onAccuracyChanged(sensor: Sensor?, accuracy: Int) {}
}
"""
write_file("android/app/src/main/java/com/habitlock/unlock/engine/FaceDownSensorEngine.kt", facedown_code)

# ==========================================
# 8. ENGINE: TimeWalletManager.kt
# ==========================================
timewallet_code = """package com.habitlock.unlock.engine

import android.content.Context
import com.habitlock.unlock.data.AppPreferences
import com.habitlock.unlock.data.UnlockDatabaseHelper

object TimeWalletManager {

    fun getMinutes(context: Context): Int {
        return AppPreferences(context).walletMinutes
    }

    fun addMinutes(context: Context, minutes: Int, missionName: String) {
        val prefs = AppPreferences(context)
        prefs.addMinutes(minutes)
        prefs.incrementStreak()
        val db = UnlockDatabaseHelper(context)
        db.recordLedger("EARNED", minutes, missionName)
    }

    fun deductMinute(context: Context, appName: String): Boolean {
        val prefs = AppPreferences(context)
        val success = prefs.consumeMinute()
        if (success) {
            val db = UnlockDatabaseHelper(context)
            db.recordLedger("SPENT", 1, "Browsing $appName")
        }
        return success
    }
}
"""
write_file("android/app/src/main/java/com/habitlock/unlock/engine/TimeWalletManager.kt", timewallet_code)

# ==========================================
# 9. SERVICE: AppLockAccessibilityService.kt
# ==========================================
accessibility_code = """package com.habitlock.unlock.service

import android.accessibilityservice.AccessibilityService
import android.content.Intent
import android.view.accessibility.AccessibilityEvent
import com.habitlock.unlock.data.AppPreferences
import com.habitlock.unlock.data.UnlockDatabaseHelper

class AppLockAccessibilityService : AccessibilityService() {

    private lateinit var dbHelper: UnlockDatabaseHelper
    private lateinit var prefs: AppPreferences
    private var lastCheckedPackage: String = ""

    override fun onServiceConnected() {
        super.onServiceConnected()
        dbHelper = UnlockDatabaseHelper(this)
        prefs = AppPreferences(this)
    }

    override fun onAccessibilityEvent(event: AccessibilityEvent?) {
        if (event == null || event.eventType != AccessibilityEvent.TYPE_WINDOW_STATE_CHANGED) return

        val pkgName = event.packageName?.toString() ?: return
        if (pkgName == packageName) return // Allow Unlock app itself

        if (pkgName == lastCheckedPackage) return
        lastCheckedPackage = pkgName

        // Check if package is locked
        if (dbHelper.isAppLocked(pkgName)) {
            // Check remaining screen time wallet
            if (prefs.walletMinutes <= 0) {
                launchLockShield(pkgName)
            }
        }
    }

    private fun launchLockShield(targetPackage: String) {
        val intent = Intent(this, LockShieldActivity::class.java).apply {
            addFlags(Intent.FLAG_ACTIVITY_NEW_TASK)
            addFlags(Intent.FLAG_ACTIVITY_CLEAR_TOP)
            putExtra("LOCKED_PACKAGE", targetPackage)
        }
        startActivity(intent)
    }

    override fun onInterrupt() {}
}
"""
write_file("android/app/src/main/java/com/habitlock/unlock/service/AppLockAccessibilityService.kt", accessibility_code)

# ==========================================
# 10. SERVICE: LockOverlayService.kt
# ==========================================
overlay_service_code = """package com.habitlock.unlock.service

import android.app.Notification
import android.app.NotificationChannel
import android.app.NotificationManager
import android.app.PendingIntent
import android.app.Service
import android.content.Intent
import android.os.Build
import android.os.Handler
import android.os.IBinder
import android.os.Looper
import androidx.core.app.NotificationCompat
import com.habitlock.unlock.MainActivity
import com.habitlock.unlock.R
import com.habitlock.unlock.data.AppPreferences

class LockOverlayService : Service() {

    private val handler = Handler(Looper.getMainLooper())
    private lateinit var prefs: AppPreferences

    private val tickerRunnable = object : Runnable {
        override fun run() {
            updateNotification()
            handler.postDelayed(this, 60000) // update every minute
        }
    }

    override fun onCreate() {
        super.onCreate()
        prefs = AppPreferences(this)
        createNotificationChannel()
        startForeground(1001, buildNotification())
        handler.post(tickerRunnable)
    }

    private fun createNotificationChannel() {
        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.O) {
            val channel = NotificationChannel(
                "unlock_wallet_channel",
                "Unlock Screen Time Wallet",
                NotificationManager.IMPORTANCE_LOW
            )
            val manager = getSystemService(NotificationManager::class.java)
            manager.createNotificationChannel(channel)
        }
    }

    private fun buildNotification(): Notification {
        val intent = Intent(this, MainActivity::class.java)
        val pi = PendingIntent.getActivity(this, 0, intent, PendingIntent.FLAG_IMMUTABLE)

        val minutes = prefs.walletMinutes
        val contentText = if (minutes > 0) "$minutes minutes earned remaining" else "Wallet empty. Missions locked."

        return NotificationCompat.Builder(this, "unlock_wallet_channel")
            .setContentTitle("Unlock: Focus Active")
            .setContentText(contentText)
            .setSmallIcon(android.R.drawable.ic_lock_lock)
            .setContentIntent(pi)
            .setOngoing(true)
            .build()
    }

    private fun updateNotification() {
        val manager = getSystemService(NotificationManager::class.java)
        manager.notify(1001, buildNotification())
    }

    override fun onDestroy() {
        super.onDestroy()
        handler.removeCallbacks(tickerRunnable)
    }

    override fun onBind(intent: Intent?): IBinder? = null
}
"""
write_file("android/app/src/main/java/com/habitlock/unlock/service/LockOverlayService.kt", overlay_service_code)

# ==========================================
# 11. SERVICE: LockShieldActivity.kt
# ==========================================
lock_shield_code = """package com.habitlock.unlock.service

import android.content.Intent
import android.os.Bundle
import android.os.CountDownTimer
import android.view.View
import android.widget.Button
import android.widget.EditText
import android.widget.LinearLayout
import android.widget.TextView
import android.widget.Toast
import androidx.appcompat.app.AppCompatActivity
import com.habitlock.unlock.R
import com.habitlock.unlock.data.AppPreferences
import com.habitlock.unlock.ui.MissionPickerActivity

class LockShieldActivity : AppCompatActivity() {

    private lateinit var prefs: AppPreferences
    private var isEmergencyCountingDown = false
    private var countDownTimer: CountDownTimer? = null

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_lock_shield)

        prefs = AppPreferences(this)

        val targetPkg = intent.getStringExtra("LOCKED_PACKAGE") ?: "Distracting App"
        findViewById<TextView>(R.id.tvLockedAppTitle)?.text = "App is Locked"
        findViewById<TextView>(R.id.tvLockedSubtitle)?.text = "Scroll after you've earned it."

        findViewById<Button>(R.id.btnEarnTimeNow)?.setOnClickListener {
            val missionIntent = Intent(this, MissionPickerActivity::class.java)
            startActivity(missionIntent)
            finish()
        }

        setupEmergencyUnlock()
    }

    private fun setupEmergencyUnlock() {
        val btnEmergency = findViewById<Button>(R.id.btnEmergencyUnlock)
        val layoutEmergency = findViewById<LinearLayout>(R.id.layoutEmergencyConfirm)
        val tvTimer = findViewById<TextView>(R.id.tvEmergencyTimer)
        val etPhrase = findViewById<EditText>(R.id.etEmergencyPhrase)
        val btnConfirm = findViewById<Button>(R.id.btnConfirmEmergencyUnlock)

        btnEmergency?.setOnClickListener {
            if (!prefs.canUseEmergencyUnlock()) {
                Toast.makeText(this, "Daily emergency unlock limit reached (max 2/day)", Toast.LENGTH_LONG).show()
                return@setOnClickListener
            }

            btnEmergency.visibility = View.GONE
            layoutEmergency?.visibility = View.VISIBLE

            countDownTimer = object : CountDownTimer(60000, 1000) {
                override fun onTick(millisUntilFinished: Long) {
                    val sec = millisUntilFinished / 1000
                    tvTimer?.text = "Wait $sec seconds before unlock..."
                }

                override fun onFinish() {
                    tvTimer?.text = "Type sentence below to confirm breaking streak"
                    etPhrase?.isEnabled = true
                    btnConfirm?.isEnabled = true
                }
            }.start()
        }

        btnConfirm?.setOnClickListener {
            val typed = etPhrase?.text.toString().trim()
            if (typed == "I choose to break my streak") {
                prefs.recordEmergencyUnlock()
                prefs.addMinutes(15) // Grant 15 min emergency grace
                Toast.makeText(this, "Emergency unlock activated. Streak reset to 0.", Toast.LENGTH_LONG).show()
                finish()
            } else {
                Toast.makeText(this, "Type exactly: I choose to break my streak", Toast.LENGTH_SHORT).show()
            }
        }
    }

    override fun onBackPressed() {
        // Prevent dismissal by back button - redirect to home launcher
        val homeIntent = Intent(Intent.ACTION_MAIN).apply {
            addCategory(Intent.CATEGORY_HOME)
            flags = Intent.FLAG_ACTIVITY_NEW_TASK
        }
        startActivity(homeIntent)
        finish()
    }

    override fun onDestroy() {
        super.onDestroy()
        countDownTimer?.cancel()
    }
}
"""
write_file("android/app/src/main/java/com/habitlock/unlock/service/LockShieldActivity.kt", lock_shield_code)

print("Part 1: Data, Engines, and Services written successfully!")
