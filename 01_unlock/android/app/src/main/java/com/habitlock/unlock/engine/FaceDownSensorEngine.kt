package com.habitlock.unlock.engine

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
