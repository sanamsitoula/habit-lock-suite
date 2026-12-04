package com.habitlock.unlock.service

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
