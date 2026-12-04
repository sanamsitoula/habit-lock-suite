package com.habitlock.bedtimebouncer.data
data class NightRecord(val id: Long = System.currentTimeMillis(), val date: String, val winddownDone: Boolean, val bribesCount: Int, val sleepRating: Int)
