package com.habitlock.gratitudelock.data
data class GratitudeEntry(val id: Long = System.currentTimeMillis(), val date: String, val item1: String, val item2: String, val item3: String, val mood: String)
