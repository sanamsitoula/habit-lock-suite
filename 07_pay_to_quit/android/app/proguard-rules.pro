# 07_pay_to_quit ProGuard / R8 Rules
-keep class com.google.mlkit.** { *; }
-dontwarn com.google.mlkit.**
-keep class androidx.camera.** { *; }
-dontwarn androidx.camera.**
-keepclassmembers class com.habitlock.paytoquit.data.** { *; }
-keep class com.habitlock.paytoquit.data.** { *; }
