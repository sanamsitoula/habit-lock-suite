package com.habitlock.hydrolock.service

import android.app.AlarmManager
import android.app.NotificationChannel
import android.app.NotificationManager
import android.app.PendingIntent
import android.content.Context
import android.content.Intent
import android.os.Build
import android.util.Log
import com.habitlock.hydrolock.data.HydroPreferences
import java.util.Calendar

class WaterReminderAlarmManager(private val context: Context) {

    companion object {
        const val CHANNEL_ID = "hydrolock_reminders"
        const val CHANNEL_NAME = "Hydration Interval Reminders"
        const val ALARM_ACTION = "com.habitlock.hydrolock.ACTION_WATER_REMINDER"
        const val REQUEST_CODE = 2001
    }

    private val alarmManager = context.getSystemService(Context.ALARM_SERVICE) as AlarmManager
    private val prefs = HydroPreferences(context)

    fun createNotificationChannel() {
        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.O) {
            val channel = NotificationChannel(
                CHANNEL_ID,
                CHANNEL_NAME,
                NotificationManager.IMPORTANCE_HIGH
            ).apply {
                description = "Reminds you to drink water and logs thirst status"
                enableVibration(true)
                enableLights(true)
            }
            val nm = context.getSystemService(NotificationManager::class.java)
            nm.createNotificationChannel(channel)
        }
    }

    fun scheduleNextReminder() {
        createNotificationChannel()

        val intervalMs = (prefs.intervalMinutes * 60 * 1000).toLong()
        val triggerAt = System.currentTimeMillis() + intervalMs

        val intent = Intent(context, WaterReminderReceiver::class.java).apply {
            action = ALARM_ACTION
        }
        val pendingIntent = PendingIntent.getBroadcast(
            context,
            REQUEST_CODE,
            intent,
            PendingIntent.FLAG_UPDATE_CURRENT or PendingIntent.FLAG_IMMUTABLE
        )

        try {
            if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.M) {
                alarmManager.setExactAndAllowWhileIdle(
                    AlarmManager.RTC_WAKEUP,
                    triggerAt,
                    pendingIntent
                )
            } else {
                alarmManager.setExact(
                    AlarmManager.RTC_WAKEUP,
                    triggerAt,
                    pendingIntent
                )
            }
            Log.i("HydroAlarm", "Scheduled next hydration reminder in ${prefs.intervalMinutes} min")
        } catch (e: SecurityException) {
            Log.e("HydroAlarm", "Exact alarm permission missing", e)
        }
    }

    fun cancelReminders() {
        val intent = Intent(context, WaterReminderReceiver::class.java)
        val pendingIntent = PendingIntent.getBroadcast(
            context,
            REQUEST_CODE,
            intent,
            PendingIntent.FLAG_UPDATE_CURRENT or PendingIntent.FLAG_IMMUTABLE
        )
        alarmManager.cancel(pendingIntent)
    }
}
