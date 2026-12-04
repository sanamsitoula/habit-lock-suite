package com.habitlock.hydrolock

import android.app.Application
import android.util.Log

class UnlockApplication : Application() {
    override fun onCreate() {
        super.onCreate()
        Log.i("HydroLock", "HydroLock Application initialized successfully.")
    }
}
