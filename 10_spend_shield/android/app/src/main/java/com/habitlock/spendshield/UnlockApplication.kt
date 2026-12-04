package com.habitlock.spendshield

import android.app.Application
import android.util.Log

class UnlockApplication : Application() {
    override fun onCreate() {
        super.onCreate()
        Log.i("Spend Shield", "Spend Shield Application initialized successfully.")
    }
}
