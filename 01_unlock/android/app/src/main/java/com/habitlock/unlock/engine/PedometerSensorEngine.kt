package com.habitlock.unlock.engine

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
