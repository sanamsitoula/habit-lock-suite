# 03_verse_gate ProGuard / R8 Rules
-keep class com.google.mlkit.** { *; }
-dontwarn com.google.mlkit.**
-keep class androidx.camera.** { *; }
-dontwarn androidx.camera.**
-keepclassmembers class com.habitlock.versegate.data.** { *; }
-keep class com.habitlock.versegate.data.** { *; }
