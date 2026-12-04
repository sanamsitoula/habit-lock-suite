package com.habitlock.versegate

import android.app.Application
import android.util.Log

class UnlockApplication : Application() {
    override fun onCreate() {
        super.onCreate()
        Log.i("Verse Gate", "Verse Gate Application initialized successfully.")
    }
}
