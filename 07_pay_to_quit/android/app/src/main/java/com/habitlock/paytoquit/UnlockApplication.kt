package com.habitlock.paytoquit

import android.app.Application
import android.util.Log

class UnlockApplication : Application() {
    override fun onCreate() {
        super.onCreate()
        Log.i("Pay-to-Quit", "Pay-to-Quit Application initialized successfully.")
    }
}
