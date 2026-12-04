package com.habitlock.unlock.engine

import android.content.Context
import android.graphics.PointF
import com.google.mlkit.vision.common.InputImage
import com.google.mlkit.vision.pose.Pose
import com.google.mlkit.vision.pose.PoseDetection
import com.google.mlkit.vision.pose.PoseDetector
import com.google.mlkit.vision.pose.PoseLandmark
import com.google.mlkit.vision.pose.defaults.PoseDetectorOptions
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
        val options = PoseDetectorOptions.Builder()
            .setDetectorMode(PoseDetectorOptions.STREAM_MODE)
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
