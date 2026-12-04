# 04_sunlight ProGuard / R8 Rules
-keep class com.google.mlkit.** { *; }
-dontwarn com.google.mlkit.**
-keep class androidx.camera.** { *; }
-dontwarn androidx.camera.**
-keepclassmembers class com.habitlock.sunlight.data.** { *; }
-keep class com.habitlock.sunlight.data.** { *; }
