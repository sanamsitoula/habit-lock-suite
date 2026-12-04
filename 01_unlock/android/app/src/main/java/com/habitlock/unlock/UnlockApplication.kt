package com.habitlock.unlock

import android.app.Application
import android.util.Log

class UnlockApplication : Application() {
    override fun onCreate() {
        super.onCreate()
        Log.i("Unlock", "Unlock Application initialized successfully.")
    }
}
