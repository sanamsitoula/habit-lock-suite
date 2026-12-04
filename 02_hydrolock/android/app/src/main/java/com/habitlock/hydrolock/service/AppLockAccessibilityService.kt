package com.habitlock.hydrolock.service

import android.accessibilityservice.AccessibilityService
import android.content.Intent
import android.util.Log
import android.view.accessibility.AccessibilityEvent
import com.habitlock.hydrolock.data.HydroPreferences

class AppLockAccessibilityService : AccessibilityService() {

    private lateinit var prefs: HydroPreferences

    override fun onServiceConnected() {
        super.onServiceConnected()
        prefs = HydroPreferences(this)
        Log.i("HydroLockService", "HydroLock Accessibility Service Active. Monitoring thirst lock.")
    }

    override fun onAccessibilityEvent(event: AccessibilityEvent?) {
        if (event == null || event.eventType != AccessibilityEvent.TYPE_WINDOW_STATE_CHANGED) return

        val packageName = event.packageName?.toString() ?: return
        if (packageName == this.packageName) return

        // Intercept if targeted app is opened AND hydration is overdue
        if (prefs.lockedPackages.contains(packageName)) {
            if (prefs.isThirstyOverdue) {
                Log.w("HydroLockService", "Blocking $packageName because hydration check is overdue!")
                triggerThirstShield(packageName)
            }
        }
    }

    private fun triggerThirstShield(lockedPackage: String) {
        val intent = Intent(this, LockShieldActivity::class.java).apply {
            addFlags(Intent.FLAG_ACTIVITY_NEW_TASK or Intent.FLAG_ACTIVITY_CLEAR_TOP)
            putExtra("EXTRA_LOCKED_PACKAGE", lockedPackage)
        }
        startActivity(intent)
    }

    override fun onInterrupt() {
        Log.w("HydroLockService", "Service interrupted.")
    }
}
