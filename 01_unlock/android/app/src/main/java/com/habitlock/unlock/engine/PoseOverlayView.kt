package com.habitlock.unlock.engine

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
