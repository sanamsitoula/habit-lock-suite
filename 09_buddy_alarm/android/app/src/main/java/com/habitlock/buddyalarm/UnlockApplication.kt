package com.habitlock.buddyalarm

import android.app.Application
import android.util.Log

class UnlockApplication : Application() {
    override fun onCreate() {
        super.onCreate()
        Log.i("Buddy Alarm", "Buddy Alarm Application initialized successfully.")
    }
}
