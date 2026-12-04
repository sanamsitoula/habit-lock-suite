package com.habitlock.studylock.service
import android.accessibilityservice.AccessibilityService
import android.content.Intent
import android.view.accessibility.AccessibilityEvent
import com.habitlock.studylock.data.StudyDatabaseHelper
import com.habitlock.studylock.data.StudyPreferences
class AppLockAccessibilityService : AccessibilityService() {
    private lateinit var db: StudyDatabaseHelper
    private lateinit var prefs: StudyPreferences
    override fun onServiceConnected() { super.onServiceConnected(); db = StudyDatabaseHelper(this); prefs = StudyPreferences(this) }
    override fun onAccessibilityEvent(event: AccessibilityEvent?) {
        if (event?.eventType != AccessibilityEvent.TYPE_WINDOW_STATE_CHANGED) return
        val pkg = event.packageName?.toString() ?: return
        if (pkg == packageName) return
        if (db.isAppLocked(pkg) && prefs.rewardMinutes <= 0) {
            val i = Intent(this, LockShieldActivity::class.java).apply { addFlags(Intent.FLAG_ACTIVITY_NEW_TASK or Intent.FLAG_ACTIVITY_CLEAR_TOP) }
            startActivity(i)
        }
    }
    override fun onInterrupt() {}
}
