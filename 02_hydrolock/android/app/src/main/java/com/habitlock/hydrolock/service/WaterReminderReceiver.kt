package com.habitlock.hydrolock.service

import android.app.NotificationManager
import android.app.PendingIntent
import android.content.BroadcastReceiver
import android.content.Context
import android.content.Intent
import android.util.Log
import androidx.core.app.NotificationCompat
import com.habitlock.hydrolock.MainActivity
import com.habitlock.hydrolock.R
import com.habitlock.hydrolock.data.HydroPreferences
import com.habitlock.hydrolock.ui.DrinkCheckActivity

class WaterReminderReceiver : BroadcastReceiver() {

    override fun onReceive(context: Context, intent: Intent) {
        Log.i("HydroReceiver", "Received water reminder alarm broadcast")

        val prefs = HydroPreferences(context)
        // Mark status as thirsty / overdue after grace period
        prefs.isThirstyOverdue = true

        val nm = context.getSystemService(Context.NOTIFICATION_SERVICE) as NotificationManager

        val openAppIntent = Intent(context, DrinkCheckActivity::class.java).apply {
            flags = Intent.FLAG_ACTIVITY_NEW_TASK or Intent.FLAG_ACTIVITY_CLEAR_TOP
        }
        val pendingIntent = PendingIntent.getActivity(
            context,
            0,
            openAppIntent,
            PendingIntent.FLAG_UPDATE_CURRENT or PendingIntent.FLAG_IMMUTABLE
        )

        val notification = NotificationCompat.Builder(context, WaterReminderAlarmManager.CHANNEL_ID)
            .setSmallIcon(R.drawable.ic_water_drop)
            .setContentTitle("Time to Hydrate! 💧")
            .setContentText("Drink 250ml now. Distracting apps are locked until verified.")
            .setPriority(NotificationCompat.PRIORITY_HIGH)
            .setCategory(NotificationCompat.CATEGORY_ALARM)
            .setAutoCancel(true)
            .setContentIntent(pendingIntent)
            .addAction(R.drawable.ic_camera, "Verify Drink", pendingIntent)
            .build()

        nm.notify(101, notification)

        // Reschedule next cycle
        WaterReminderAlarmManager(context).scheduleNextReminder()
    }
}
