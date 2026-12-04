package com.habitlock.spendshield.data
data class ImpulsePause(val id: Long = System.currentTimeMillis(), val item: String, val amount: Double, val currency: String, val decision: String)
