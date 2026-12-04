# 10_spend_shield ProGuard / R8 Rules
-keep class com.google.mlkit.** { *; }
-dontwarn com.google.mlkit.**
-keep class androidx.camera.** { *; }
-dontwarn androidx.camera.**
-keepclassmembers class com.habitlock.spendshield.data.** { *; }
-keep class com.habitlock.spendshield.data.** { *; }
