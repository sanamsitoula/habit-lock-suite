package com.habitlock.unlock.service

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
