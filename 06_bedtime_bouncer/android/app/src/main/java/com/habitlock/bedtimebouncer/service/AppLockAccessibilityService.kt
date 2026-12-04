package com.habitlock.bedtimebouncer.service
import android.accessibilityservice.AccessibilityService
import android.content.Intent
import android.view.accessibility.AccessibilityEvent
import com.habitlock.bedtimebouncer.data.BouncerDatabaseHelper
import com.habitlock.bedtimebouncer.data.BouncerPreferences
class AppLockAccessibilityService : AccessibilityService() {
    private lateinit var db: BouncerDatabaseHelper
    private lateinit var prefs: BouncerPreferences
    override fun onServiceConnected() { super.onServiceConnected(); db = BouncerDatabaseHelper(this); prefs = BouncerPreferences(this) }
    override fun onAccessibilityEvent(event: AccessibilityEvent?) {
        if (event?.eventType != AccessibilityEvent.TYPE_WINDOW_STATE_CHANGED) return
        val pkg = event.packageName?.toString() ?: return
        if (pkg == packageName) return
        if (db.isAppLocked(pkg) && prefs.isPastBedtime()) {
            val i = Intent(this, LockShieldActivity::class.java).apply { addFlags(Intent.FLAG_ACTIVITY_NEW_TASK or Intent.FLAG_ACTIVITY_CLEAR_TOP) }
            startActivity(i)
        }
    }
    override fun onInterrupt() {}
}
