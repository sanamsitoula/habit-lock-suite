package com.habitlock.studylock

import android.app.Application
import android.util.Log

class UnlockApplication : Application() {
    override fun onCreate() {
        super.onCreate()
        Log.i("StudyLock", "StudyLock Application initialized successfully.")
    }
}
