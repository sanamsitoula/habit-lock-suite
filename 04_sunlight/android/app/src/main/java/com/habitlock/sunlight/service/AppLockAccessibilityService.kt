package com.habitlock.sunlight.service

import android.accessibilityservice.AccessibilityService
import android.content.Intent
import android.view.accessibility.AccessibilityEvent
import com.habitlock.sunlight.data.SunlightDatabaseHelper
import com.habitlock.sunlight.data.SunlightPreferences

class AppLockAccessibilityService : AccessibilityService() {
    private lateinit var db: SunlightDatabaseHelper
    private lateinit var prefs: SunlightPreferences

    override fun onServiceConnected() {
        super.onServiceConnected()
        db = SunlightDatabaseHelper(this)
        prefs = SunlightPreferences(this)
    }

    override fun onAccessibilityEvent(event: AccessibilityEvent?) {
        if (event?.eventType != AccessibilityEvent.TYPE_WINDOW_STATE_CHANGED) return
        val pkg = event.packageName?.toString() ?: return
        if (pkg == packageName) return

        if (db.isAppLocked(pkg) && !prefs.isSunSessionDoneToday) {
            val i = Intent(this, LockShieldActivity::class.java).apply {
                addFlags(Intent.FLAG_ACTIVITY_NEW_TASK or Intent.FLAG_ACTIVITY_CLEAR_TOP)
            }
            startActivity(i)
        }
    }
    override fun onInterrupt() {}
}
