package com.habitlock.paytoquit.engine
import android.content.Context
import android.location.Location
class GeofenceVerifierEngine(context: Context) {
    fun verifyGymStay(location: Location, gymLat: Double, gymLng: Double, durationMinutes: Int): Boolean {
        // Detect mock location
        if (location.isFromMockProvider) return false
        val results = FloatArray(1)
        Location.distanceBetween(location.latitude, location.longitude, gymLat, gymLng, results)
        return results[0] <= 100f && durationMinutes >= 30
    }
}
