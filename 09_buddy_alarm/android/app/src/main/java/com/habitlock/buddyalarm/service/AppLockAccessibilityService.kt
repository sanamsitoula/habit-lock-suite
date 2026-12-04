package com.habitlock.buddyalarm.service

import android.accessibilityservice.AccessibilityService
import android.content.Intent
import android.util.Log
import android.view.accessibility.AccessibilityEvent
import com.habitlock.buddyalarm.data.AppPreferences

class AppLockAccessibilityService : AccessibilityService() {

    private lateinit var prefs: AppPreferences

    override fun onServiceConnected() {
        super.onServiceConnected()
        prefs = AppPreferences(this)
        Log.i("Buddy AlarmService", "AppLock Accessibility Service connected and monitoring foreground apps.")
    }

    override fun onAccessibilityEvent(event: AccessibilityEvent?) {
        if (event == null || event.eventType != AccessibilityEvent.TYPE_WINDOW_STATE_CHANGED) return

        val packageName = event.packageName?.toString() ?: return

        // Ignore our own package
        if (packageName == this.packageName) return

        // Check if app is in locked list and time wallet is empty
        if (prefs.lockedPackages.contains(packageName)) {
            if (prefs.walletMinutes <= 0) {
                Log.w("Buddy AlarmService", "Blocked access to $packageName. Shield overlay triggering.")
                triggerLockShield(packageName)
            } else {
                Log.d("Buddy AlarmService", "Allowed $packageName - time wallet has ${prefs.walletMinutes} min left.")
            }
        }
    }

    private fun triggerLockShield(lockedPackage: String) {
        val intent = Intent(this, LockShieldActivity::class.java).apply {
            addFlags(Intent.FLAG_ACTIVITY_NEW_TASK or Intent.FLAG_ACTIVITY_CLEAR_TOP)
            putExtra("EXTRA_LOCKED_PACKAGE", lockedPackage)
        }
        startActivity(intent)
    }

    override fun onInterrupt() {
        Log.w("Buddy AlarmService", "Accessibility service interrupted.")
    }
}
