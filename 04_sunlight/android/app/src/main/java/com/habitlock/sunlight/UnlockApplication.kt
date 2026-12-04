package com.habitlock.sunlight

import android.app.Application
import android.util.Log

class UnlockApplication : Application() {
    override fun onCreate() {
        super.onCreate()
        Log.i("Sunlight", "Sunlight Application initialized successfully.")
    }
}
