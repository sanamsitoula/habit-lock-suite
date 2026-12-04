# 05_studylock ProGuard / R8 Rules
-keep class com.google.mlkit.** { *; }
-dontwarn com.google.mlkit.**
-keep class androidx.camera.** { *; }
-dontwarn androidx.camera.**
-keepclassmembers class com.habitlock.studylock.data.** { *; }
-keep class com.habitlock.studylock.data.** { *; }
