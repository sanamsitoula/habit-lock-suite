# HydroLock ProGuard / R8 Rules

# Preserve Google ML Kit models & metadata
-keep class com.google.mlkit.** { *; }
-dontwarn com.google.mlkit.**

# Preserve CameraX classes
-keep class androidx.camera.** { *; }
-dontwarn androidx.camera.**

# Preserve Gson serializable data classes
-keepclassmembers class com.habitlock.hydrolock.data.** { *; }
-keep class com.habitlock.hydrolock.data.** { *; }
