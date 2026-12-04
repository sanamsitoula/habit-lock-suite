package com.habitlock.versegate.service

import android.accessibilityservice.AccessibilityService
import android.content.Intent
import android.view.accessibility.AccessibilityEvent
import com.habitlock.versegate.data.VerseDatabaseHelper
import com.habitlock.versegate.data.VersePreferences

class AppLockAccessibilityService : AccessibilityService() {
    private lateinit var db: VerseDatabaseHelper
    private lateinit var prefs: VersePreferences

    override fun onServiceConnected() {
        super.onServiceConnected()
        db = VerseDatabaseHelper(this)
        prefs = VersePreferences(this)
    }

    override fun onAccessibilityEvent(event: AccessibilityEvent?) {
        if (event == null || event.eventType != AccessibilityEvent.TYPE_WINDOW_STATE_CHANGED) return
        val pkg = event.packageName?.toString() ?: return
        if (pkg == packageName) return

        if (db.isAppLocked(pkg) && !prefs.isGateOpenToday) {
            val intent = Intent(this, LockShieldActivity::class.java).apply {
                addFlags(Intent.FLAG_ACTIVITY_NEW_TASK or Intent.FLAG_ACTIVITY_CLEAR_TOP)
            }
            startActivity(intent)
        }
    }

    override fun onInterrupt() {}
}
