import os

BASE = r"D:\claude_project\habit apps\01_unlock"
ANDROID_DIR = os.path.join(BASE, "android")
APP_SRC = os.path.join(ANDROID_DIR, "app", "src", "main")
RES_DIR = os.path.join(APP_SRC, "res")

def write_file(rel_path, content):
    full_path = os.path.join(BASE, rel_path)
    os.makedirs(os.path.dirname(full_path), exist_ok=True)
    with open(full_path, "w", encoding="utf-8") as f:
        f.write(content.strip() + "\n")
    print(f"Generated: {rel_path}")

# ==========================================
# 1. VALUES: colors.xml
# ==========================================
colors_xml = """<?xml version="1.0" encoding="utf-8"?>
<resources>
    <!-- Unlock Brand Electric Green Palette -->
    <color name="primary_accent">#22C55E</color>
    <color name="primary_accent_glow">#4422C55E</color>
    <color name="primary_accent_light">#86EFAC</color>
    <color name="bg_dark">#0B0F17</color>
    <color name="surface_dark">#121824</color>
    <color name="surface_card">#1A2234</color>
    <color name="surface_card_selected">#233049</color>
    <color name="text_primary">#F8FAFC</color>
    <color name="text_secondary">#94A3B8</color>
    <color name="text_muted">#64748B</color>
    <color name="border_glass">#2A364F</color>
    <color name="danger_red">#EF4444</color>
    <color name="warning_amber">#F59E0B</color>
    <color name="flame_orange">#F97316</color>
</resources>
"""
write_file("android/app/src/main/res/values/colors.xml", colors_xml)

# ==========================================
# 2. VALUES: strings.xml
# ==========================================
strings_xml = """<?xml version="1.0" encoding="utf-8"?>
<resources>
    <string name="app_name">Unlock</string>
    <string name="app_tagline">Scroll after you\'ve earned it.</string>
    <string name="mission_squats_title">20 Squats</string>
    <string name="mission_pushups_title">10 Push-ups</string>
    <string name="mission_walk_title">500 Steps</string>
    <string name="mission_read_title">5-Min Micro Reading</string>
    <string name="mission_breathe_title">2-Min Guided Breath</string>
</resources>
"""
write_file("android/app/src/main/res/values/strings.xml", strings_xml)

# ==========================================
# 3. VALUES: themes.xml
# ==========================================
themes_xml = """<?xml version="1.0" encoding="utf-8"?>
<resources>
    <style name="Theme.HabitLock" parent="Theme.Material3.Dark.NoActionBar">
        <item name="colorPrimary">@color/primary_accent</item>
        <item name="colorSecondary">@color/primary_accent_light</item>
        <item name="android:windowBackground">@color/bg_dark</item>
        <item name="android:statusBarColor">@color/bg_dark</item>
        <item name="android:navigationBarColor">@color/bg_dark</item>
    </style>

    <style name="Theme.HabitLock.ShieldOverlay" parent="Theme.Material3.Dark.NoActionBar">
        <item name="android:windowBackground">#F00B0F17</item>
        <item name="android:windowIsTranslucent">true</item>
        <item name="android:windowFullscreen">true</item>
    </style>
</resources>
"""
write_file("android/app/src/main/res/values/themes.xml", themes_xml)

# ==========================================
# 4. DRAWABLES: Icons
# ==========================================
ic_flame = """<vector xmlns:android="http://schemas.android.com/apk/res/android"
    android:width="24dp"
    android:height="24dp"
    android:viewportWidth="24"
    android:viewportHeight="24">
    <path
        android:fillColor="#F97316"
        android:pathData="M12,2C10.5,4 8,7.5 8,11c0,3.31 2.69,6 6,6s6,-2.69 6,-6c0,-2.5 -1.5,-5 -3.5,-7c-0.5,2 -2,3.5 -3.5,3.5c-0.5,0 -1,-0.2 -1.5,-0.5C9.5,6.5 11,4 12,2z"/>
</vector>
"""
write_file("android/app/src/main/res/drawable/ic_flame.xml", ic_flame)

ic_shield = """<vector xmlns:android="http://schemas.android.com/apk/res/android"
    android:width="24dp"
    android:height="24dp"
    android:viewportWidth="24"
    android:viewportHeight="24">
    <path
        android:fillColor="#22C55E"
        android:pathData="M12,2L4,5v6.09c0,5.05 3.41,9.76 8,10.91c4.59,-1.15 8,-5.86 8,-10.91V5L12,2zM12,12h5c-0.47,3.39 -2.57,6.42 -5,7.24V12H7v-4.8l5,-1.88V12z"/>
</vector>
"""
write_file("android/app/src/main/res/drawable/ic_shield.xml", ic_shield)

# ==========================================
# 5. LAYOUTS: activity_main.xml
# ==========================================
layout_main = """<?xml version="1.0" encoding="utf-8"?>
<ScrollView xmlns:android="http://schemas.android.com/apk/res/android"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    android:background="@color/bg_dark"
    android:fillViewport="true">

    <LinearLayout
        android:layout_width="match_parent"
        android:layout_height="wrap_content"
        android:orientation="vertical"
        android:padding="24dp">

        <!-- Header -->
        <RelativeLayout
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:layout_marginBottom="24dp">

            <LinearLayout
                android:layout_width="wrap_content"
                android:layout_height="wrap_content"
                android:orientation="vertical">
                <TextView
                    android:id="@+id/tvTitle"
                    android:layout_width="wrap_content"
                    android:layout_height="wrap_content"
                    android:text="Unlock"
                    android:textColor="@color/text_primary"
                    android:textSize="32sp"
                    android:textStyle="bold" />
                <TextView
                    android:id="@+id/tvTagline"
                    android:layout_width="wrap_content"
                    android:layout_height="wrap_content"
                    android:text="Scroll after you've earned it."
                    android:textColor="@color/text_secondary"
                    android:textSize="14sp" />
            </LinearLayout>

            <LinearLayout
                android:layout_width="wrap_content"
                android:layout_height="wrap_content"
                android:layout_alignParentEnd="true"
                android:gravity="center_vertical"
                android:orientation="horizontal">
                <ImageButton
                    android:id="@+id/btnStats"
                    android:layout_width="44dp"
                    android:layout_height="44dp"
                    android:background="?attr/selectableItemBackgroundBorderless"
                    android:src="@android:drawable/ic_menu_sort_by_size"
                    android:tint="@color/text_primary" />
                <ImageButton
                    android:id="@+id/btnSettings"
                    android:layout_width="44dp"
                    android:layout_height="44dp"
                    android:layout_marginStart="8dp"
                    android:background="?attr/selectableItemBackgroundBorderless"
                    android:src="@android:drawable/ic_menu_manage"
                    android:tint="@color/text_primary" />
            </LinearLayout>
        </RelativeLayout>

        <!-- Time Wallet Hero Card -->
        <LinearLayout
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:background="@color/surface_card"
            android:elevation="4dp"
            android:gravity="center"
            android:orientation="vertical"
            android:padding="32dp">

            <TextView
                android:layout_width="wrap_content"
                android:layout_height="wrap_content"
                android:text="TIME WALLET BALANCE"
                android:textColor="@color/text_muted"
                android:textSize="12sp"
                android:textStyle="bold"
                android:letterSpacing="0.1" />

            <LinearLayout
                android:layout_width="wrap_content"
                android:layout_height="wrap_content"
                android:gravity="baseline"
                android:orientation="horizontal"
                android:layout_marginTop="8dp">
                <TextView
                    android:id="@+id/tvWalletMinutes"
                    android:layout_width="wrap_content"
                    android:layout_height="wrap_content"
                    android:text="15"
                    android:textColor="@color/primary_accent"
                    android:textSize="72sp"
                    android:textStyle="bold" />
                <TextView
                    android:layout_width="wrap_content"
                    android:layout_height="wrap_content"
                    android:text=" MIN"
                    android:textColor="@color/text_secondary"
                    android:textSize="24sp"
                    android:textStyle="bold" />
            </LinearLayout>

            <ProgressBar
                android:id="@+id/pbWalletProgress"
                style="?android:attr/progressBarStyleHorizontal"
                android:layout_width="220dp"
                android:layout_height="8dp"
                android:layout_marginTop="16dp"
                android:max="100"
                android:progress="25"
                android:progressTint="@color/primary_accent" />

            <TextView
                android:id="@+id/tvGoalTarget"
                android:layout_width="wrap_content"
                android:layout_height="wrap_content"
                android:layout_marginTop="8dp"
                android:text="Daily limit: 60 min"
                android:textColor="@color/text_muted"
                android:textSize="13sp" />
        </LinearLayout>

        <!-- Quick Stats Row -->
        <LinearLayout
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:layout_marginTop="16dp"
            android:orientation="horizontal">

            <!-- Streak Card -->
            <LinearLayout
                android:layout_width="0dp"
                android:layout_height="wrap_content"
                android:layout_weight="1"
                android:layout_marginEnd="8dp"
                android:background="@color/surface_card"
                android:orientation="vertical"
                android:padding="16dp">
                <TextView
                    android:layout_width="wrap_content"
                    android:layout_height="wrap_content"
                    android:text="STREAK"
                    android:textColor="@color/text_muted"
                    android:textSize="11sp"
                    android:textStyle="bold" />
                <TextView
                    android:id="@+id/tvStreakCount"
                    android:layout_width="wrap_content"
                    android:layout_height="wrap_content"
                    android:layout_marginTop="4dp"
                    android:text="3d 🔥"
                    android:textColor="@color/flame_orange"
                    android:textSize="22sp"
                    android:textStyle="bold" />
            </LinearLayout>

            <!-- Earned Today Card -->
            <LinearLayout
                android:layout_width="0dp"
                android:layout_height="wrap_content"
                android:layout_weight="1"
                android:layout_marginStart="8dp"
                android:background="@color/surface_card"
                android:orientation="vertical"
                android:padding="16dp">
                <TextView
                    android:layout_width="wrap_content"
                    android:layout_height="wrap_content"
                    android:text="EARNED TODAY"
                    android:textColor="@color/text_muted"
                    android:textSize="11sp"
                    android:textStyle="bold" />
                <TextView
                    android:id="@+id/tvEarnedToday"
                    android:layout_width="wrap_content"
                    android:layout_height="wrap_content"
                    android:layout_marginTop="4dp"
                    android:text="+30 min"
                    android:textColor="@color/primary_accent"
                    android:textSize="22sp"
                    android:textStyle="bold" />
            </LinearLayout>
        </LinearLayout>

        <!-- Primary Action: Earn Time Now -->
        <Button
            android:id="@+id/btnEarnTimeNow"
            android:layout_width="match_parent"
            android:layout_height="60dp"
            android:layout_marginTop="24dp"
            android:backgroundTint="@color/primary_accent"
            android:text="⚡ Choose a Mission to Earn Time"
            android:textColor="@color/bg_dark"
            android:textSize="16sp"
            android:textStyle="bold" />

        <!-- Quick Mission Shortcuts -->
        <TextView
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:layout_marginTop="28dp"
            android:layout_marginBottom="12dp"
            android:text="FAST MISSIONS"
            android:textColor="@color/text_secondary"
            android:textSize="13sp"
            android:textStyle="bold" />

        <LinearLayout
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:orientation="horizontal">

            <Button
                android:id="@+id/btnQuickSquat"
                android:layout_width="0dp"
                android:layout_height="wrap_content"
                android:layout_weight="1"
                android:layout_marginEnd="6dp"
                android:backgroundTint="@color/surface_card"
                android:text="🏋️ 20 Squats\\n(+15m)"
                android:textColor="@color/text_primary" />

            <Button
                android:id="@+id/btnQuickWalk"
                android:layout_width="0dp"
                android:layout_height="wrap_content"
                android:layout_weight="1"
                android:layout_marginStart="6dp"
                android:backgroundTint="@color/surface_card"
                android:text="🚶 500 Steps\\n(+10m)"
                android:textColor="@color/text_primary" />
        </LinearLayout>

        <!-- Pro Banner -->
        <Button
            android:id="@+id/btnProBanner"
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:layout_marginTop="24dp"
            android:backgroundTint="@color/surface_card"
            android:text="👑 Unlock Pro — Unlimited Apps &amp; Schedules"
            android:textColor="@color/primary_accent_light"
            android:textSize="13sp" />

        <!-- Dev test shield -->
        <Button
            android:id="@+id/btnTestShield"
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:layout_marginTop="12dp"
            android:backgroundTint="#202A364F"
            android:text="Preview Lock Shield"
            android:textColor="@color/text_muted"
            android:textSize="12sp" />

    </LinearLayout>
</ScrollView>
"""
write_file("android/app/src/main/res/layout/activity_main.xml", layout_main)

# ==========================================
# 6. LAYOUTS: activity_lock_shield.xml
# ==========================================
layout_shield = """<?xml version="1.0" encoding="utf-8"?>
<LinearLayout xmlns:android="http://schemas.android.com/apk/res/android"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    android:background="#FA0B0F17"
    android:gravity="center"
    android:orientation="vertical"
    android:padding="32dp">

    <ImageView
        android:layout_width="72dp"
        android:layout_height="72dp"
        android:src="@drawable/ic_shield"
        android:tint="@color/primary_accent" />

    <TextView
        android:id="@+id/tvLockedAppTitle"
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:layout_marginTop="24dp"
        android:text="App is Locked"
        android:textColor="@color/text_primary"
        android:textSize="28sp"
        android:textStyle="bold" />

    <TextView
        android:id="@+id/tvLockedSubtitle"
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:layout_marginTop="8dp"
        android:text="Scroll after you've earned it."
        android:textColor="@color/text_secondary"
        android:textSize="16sp" />

    <TextView
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:layout_marginTop="32dp"
        android:background="@color/surface_card"
        android:paddingStart="20dp"
        android:paddingTop="10dp"
        android:paddingEnd="20dp"
        android:paddingBottom="10dp"
        android:text="Time Wallet: 0 Minutes"
        android:textColor="@color/danger_red"
        android:textSize="14sp"
        android:textStyle="bold" />

    <Button
        android:id="@+id/btnEarnTimeNow"
        android:layout_width="match_parent"
        android:layout_height="56dp"
        android:layout_marginTop="36dp"
        android:backgroundTint="@color/primary_accent"
        android:text="⚡ Complete a Mission (+15m)"
        android:textColor="@color/bg_dark"
        android:textSize="16sp"
        android:textStyle="bold" />

    <Button
        android:id="@+id/btnEmergencyUnlock"
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:layout_marginTop="24dp"
        android:background="?attr/selectableItemBackground"
        android:text="Emergency Unlock"
        android:textColor="@color/text_muted"
        android:textSize="13sp" />

    <LinearLayout
        android:id="@+id/layoutEmergencyConfirm"
        android:layout_width="match_parent"
        android:layout_height="wrap_content"
        android:layout_marginTop="16dp"
        android:background="@color/surface_card"
        android:orientation="vertical"
        android:padding="16dp"
        android:visibility="gone">

        <TextView
            android:id="@+id/tvEmergencyTimer"
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:text="Wait 60s..."
            android:textColor="@color/warning_amber"
            android:textSize="13sp" />

        <EditText
            android:id="@+id/etEmergencyPhrase"
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:layout_marginTop="8dp"
            android:enabled="false"
            android:hint="Type: I choose to break my streak"
            android:textColor="@color/text_primary"
            android:textColorHint="@color/text_muted"
            android:textSize="13sp" />

        <Button
            android:id="@+id/btnConfirmEmergencyUnlock"
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:layout_marginTop="8dp"
            android:backgroundTint="@color/danger_red"
            android:enabled="false"
            android:text="Confirm Break Streak"
            android:textColor="@color/text_primary" />
    </LinearLayout>

</LinearLayout>
"""
write_file("android/app/src/main/res/layout/activity_lock_shield.xml", layout_shield)

# ==========================================
# 7. LAYOUTS: activity_mission_picker.xml
# ==========================================
layout_picker = """<?xml version="1.0" encoding="utf-8"?>
<ScrollView xmlns:android="http://schemas.android.com/apk/res/android"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    android:background="@color/bg_dark"
    android:fillViewport="true">

    <LinearLayout
        android:layout_width="match_parent"
        android:layout_height="wrap_content"
        android:orientation="vertical"
        android:padding="24dp">

        <RelativeLayout
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:layout_marginBottom="24dp">
            <ImageButton
                android:id="@+id/btnBack"
                android:layout_width="44dp"
                android:layout_height="44dp"
                android:background="?attr/selectableItemBackgroundBorderless"
                android:src="@android:drawable/ic_menu_revert"
                android:tint="@color/text_primary" />
            <TextView
                android:layout_width="wrap_content"
                android:layout_height="wrap_content"
                android:layout_centerVertical="true"
                android:layout_marginStart="52dp"
                android:text="Choose Your Mission"
                android:textColor="@color/text_primary"
                android:textSize="22sp"
                android:textStyle="bold" />
        </RelativeLayout>

        <!-- Mission 1: Squats -->
        <LinearLayout
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:background="@color/surface_card"
            android:orientation="vertical"
            android:padding="20dp"
            android:layout_marginBottom="16dp">
            <RelativeLayout android:layout_width="match_parent" android:layout_height="wrap_content">
                <TextView
                    android:layout_width="wrap_content"
                    android:layout_height="wrap_content"
                    android:text="🏋️ 20 SQUATS"
                    android:textColor="@color/text_primary"
                    android:textSize="18sp"
                    android:textStyle="bold" />
                <TextView
                    android:layout_width="wrap_content"
                    android:layout_height="wrap_content"
                    android:layout_alignParentEnd="true"
                    android:text="+15 MIN"
                    android:textColor="@color/primary_accent"
                    android:textSize="16sp"
                    android:textStyle="bold" />
            </RelativeLayout>
            <TextView
                android:layout_width="wrap_content"
                android:layout_height="wrap_content"
                android:layout_marginTop="6dp"
                android:text="Front camera on-device AI counts depth and reps."
                android:textColor="@color/text_secondary"
                android:textSize="14sp" />
            <Button
                android:id="@+id/btnStartSquats"
                android:layout_width="match_parent"
                android:layout_height="wrap_content"
                android:layout_marginTop="14dp"
                android:backgroundTint="@color/primary_accent"
                android:text="Start Squats"
                android:textColor="@color/bg_dark" />
        </LinearLayout>

        <!-- Mission 2: Push-ups -->
        <LinearLayout
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:background="@color/surface_card"
            android:orientation="vertical"
            android:padding="20dp"
            android:layout_marginBottom="16dp">
            <RelativeLayout android:layout_width="match_parent" android:layout_height="wrap_content">
                <TextView
                    android:layout_width="wrap_content"
                    android:layout_height="wrap_content"
                    android:text="💪 10 PUSH-UPS"
                    android:textColor="@color/text_primary"
                    android:textSize="18sp"
                    android:textStyle="bold" />
                <TextView
                    android:layout_width="wrap_content"
                    android:layout_height="wrap_content"
                    android:layout_alignParentEnd="true"
                    android:text="+15 MIN"
                    android:textColor="@color/primary_accent"
                    android:textSize="16sp"
                    android:textStyle="bold" />
            </RelativeLayout>
            <TextView
                android:layout_width="wrap_content"
                android:layout_height="wrap_content"
                android:layout_marginTop="6dp"
                android:text="Camera tracks elbow flexion and straight spine plank."
                android:textColor="@color/text_secondary"
                android:textSize="14sp" />
            <Button
                android:id="@+id/btnStartPushups"
                android:layout_width="match_parent"
                android:layout_height="wrap_content"
                android:layout_marginTop="14dp"
                android:backgroundTint="@color/primary_accent"
                android:text="Start Push-ups"
                android:textColor="@color/bg_dark" />
        </LinearLayout>

        <!-- Mission 3: Walk -->
        <LinearLayout
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:background="@color/surface_card"
            android:orientation="vertical"
            android:padding="20dp"
            android:layout_marginBottom="16dp">
            <RelativeLayout android:layout_width="match_parent" android:layout_height="wrap_content">
                <TextView
                    android:layout_width="wrap_content"
                    android:layout_height="wrap_content"
                    android:text="🚶 500 STEPS"
                    android:textColor="@color/text_primary"
                    android:textSize="18sp"
                    android:textStyle="bold" />
                <TextView
                    android:layout_width="wrap_content"
                    android:layout_height="wrap_content"
                    android:layout_alignParentEnd="true"
                    android:text="+10 MIN"
                    android:textColor="@color/primary_accent"
                    android:textSize="16sp"
                    android:textStyle="bold" />
            </RelativeLayout>
            <TextView
                android:layout_width="wrap_content"
                android:layout_height="wrap_content"
                android:layout_marginTop="6dp"
                android:text="Get on your feet. Sensor counts 500 steps."
                android:textColor="@color/text_secondary"
                android:textSize="14sp" />
            <Button
                android:id="@+id/btnStartWalk"
                android:layout_width="match_parent"
                android:layout_height="wrap_content"
                android:layout_marginTop="14dp"
                android:backgroundTint="@color/surface_card_selected"
                android:text="Start Walk Tracker"
                android:textColor="@color/text_primary" />
        </LinearLayout>

        <!-- Mission 4: Read -->
        <LinearLayout
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:background="@color/surface_card"
            android:orientation="vertical"
            android:padding="20dp"
            android:layout_marginBottom="16dp">
            <RelativeLayout android:layout_width="match_parent" android:layout_height="wrap_content">
                <TextView
                    android:layout_width="wrap_content"
                    android:layout_height="wrap_content"
                    android:text="📖 5-MIN READING"
                    android:textColor="@color/text_primary"
                    android:textSize="18sp"
                    android:textStyle="bold" />
                <TextView
                    android:layout_width="wrap_content"
                    android:layout_height="wrap_content"
                    android:layout_alignParentEnd="true"
                    android:text="+10 MIN"
                    android:textColor="@color/primary_accent"
                    android:textSize="16sp"
                    android:textStyle="bold" />
            </RelativeLayout>
            <TextView
                android:layout_width="wrap_content"
                android:layout_height="wrap_content"
                android:layout_marginTop="6dp"
                android:text="Read short essay or rest phone still."
                android:textColor="@color/text_secondary"
                android:textSize="14sp" />
            <Button
                android:id="@+id/btnStartReading"
                android:layout_width="match_parent"
                android:layout_height="wrap_content"
                android:layout_marginTop="14dp"
                android:backgroundTint="@color/surface_card_selected"
                android:text="Start Reading"
                android:textColor="@color/text_primary" />
        </LinearLayout>

        <!-- Mission 5: Breathe -->
        <LinearLayout
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:background="@color/surface_card"
            android:orientation="vertical"
            android:padding="20dp">
            <RelativeLayout android:layout_width="match_parent" android:layout_height="wrap_content">
                <TextView
                    android:layout_width="wrap_content"
                    android:layout_height="wrap_content"
                    android:text="🧘 2-MIN BREATHING"
                    android:textColor="@color/text_primary"
                    android:textSize="18sp"
                    android:textStyle="bold" />
                <TextView
                    android:layout_width="wrap_content"
                    android:layout_height="wrap_content"
                    android:layout_alignParentEnd="true"
                    android:text="+5 MIN"
                    android:textColor="@color/primary_accent"
                    android:textSize="16sp"
                    android:textStyle="bold" />
            </RelativeLayout>
            <TextView
                android:layout_width="wrap_content"
                android:layout_height="wrap_content"
                android:layout_marginTop="6dp"
                android:text="4-7-8 breathing circle to reset your nervous system."
                android:textColor="@color/text_secondary"
                android:textSize="14sp" />
            <Button
                android:id="@+id/btnStartBreathe"
                android:layout_width="match_parent"
                android:layout_height="wrap_content"
                android:layout_marginTop="14dp"
                android:backgroundTint="@color/surface_card_selected"
                android:text="Start Breathing"
                android:textColor="@color/text_primary" />
        </LinearLayout>

    </LinearLayout>
</ScrollView>
"""
write_file("android/app/src/main/res/layout/activity_mission_picker.xml", layout_picker)

# ==========================================
# 8. LAYOUTS: activity_camera_pose.xml
# ==========================================
layout_camera = """<?xml version="1.0" encoding="utf-8"?>
<RelativeLayout xmlns:android="http://schemas.android.com/apk/res/android"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    android:background="#000000">

    <!-- Camera Preview View -->
    <androidx.camera.view.PreviewView
        android:id="@+id/cameraPreview"
        android:layout_width="match_parent"
        android:layout_height="match_parent" />

    <!-- Overlay Skeletal Drawing Canvas -->
    <com.habitlock.unlock.engine.PoseOverlayView
        android:id="@+id/poseOverlay"
        android:layout_width="match_parent"
        android:layout_height="match_parent" />

    <!-- Top Navigation & Title Bar -->
    <RelativeLayout
        android:layout_width="match_parent"
        android:layout_height="wrap_content"
        android:background="#80000000"
        android:padding="16dp">
        <ImageButton
            android:id="@+id/btnCloseCamera"
            android:layout_width="40dp"
            android:layout_height="40dp"
            android:background="?attr/selectableItemBackgroundBorderless"
            android:src="@android:drawable/ic_menu_close_clear_cancel"
            android:tint="#FFFFFF" />
        <TextView
            android:id="@+id/tvActivityTitle"
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:layout_centerInParent="true"
            android:text="20 Squats"
            android:textColor="#FFFFFF"
            android:textSize="20sp"
            android:textStyle="bold" />
    </RelativeLayout>

    <!-- Bottom HUD Controls -->
    <LinearLayout
        android:layout_width="match_parent"
        android:layout_height="wrap_content"
        android:layout_alignParentBottom="true"
        android:background="#D00B0F17"
        android:gravity="center"
        android:orientation="vertical"
        android:padding="24dp">

        <TextView
            android:id="@+id/tvRepCounter"
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:text="0 / 20"
            android:textColor="@color/primary_accent"
            android:textSize="54sp"
            android:textStyle="bold" />

        <ProgressBar
            android:id="@+id/pbMissionProgress"
            style="?android:attr/progressBarStyleHorizontal"
            android:layout_width="260dp"
            android:layout_height="8dp"
            android:layout_marginTop="8dp"
            android:max="20"
            android:progress="0"
            android:progressTint="@color/primary_accent" />

        <TextView
            android:id="@+id/tvFeedbackTip"
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:layout_marginTop="12dp"
            android:text="Step back until hips &amp; knees are visible"
            android:textColor="@color/text_primary"
            android:textSize="15sp"
            android:textStyle="bold" />

    </LinearLayout>
</RelativeLayout>
"""
write_file("android/app/src/main/res/layout/activity_camera_pose.xml", layout_camera)

# ==========================================
# 9. LAYOUTS: activity_mission_success.xml
# ==========================================
layout_success = """<?xml version="1.0" encoding="utf-8"?>
<LinearLayout xmlns:android="http://schemas.android.com/apk/res/android"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    android:background="@color/bg_dark"
    android:gravity="center"
    android:orientation="vertical"
    android:padding="32dp">

    <TextView
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:text="🎉"
        android:textSize="64sp" />

    <TextView
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:layout_marginTop="16dp"
        android:text="Mission Complete!"
        android:textColor="@color/text_primary"
        android:textSize="28sp"
        android:textStyle="bold" />

    <TextView
        android:id="@+id/tvSuccessSubtitle"
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:layout_marginTop="8dp"
        android:text="Earned from 20 Squats"
        android:textColor="@color/text_secondary"
        android:textSize="16sp" />

    <TextView
        android:id="@+id/tvRewardBadge"
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:layout_marginTop="32dp"
        android:background="@color/surface_card"
        android:paddingStart="28dp"
        android:paddingTop="12dp"
        android:paddingEnd="28dp"
        android:paddingBottom="12dp"
        android:text="+15 MIN"
        android:textColor="@color/primary_accent"
        android:textSize="32sp"
        android:textStyle="bold" />

    <TextView
        android:id="@+id/tvNewWalletBalance"
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:layout_marginTop="24dp"
        android:text="30 min in Time Wallet"
        android:textColor="@color/text_primary"
        android:textSize="18sp" />

    <TextView
        android:id="@+id/tvUpdatedStreak"
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:layout_marginTop="8dp"
        android:text="4 Day Streak 🔥"
        android:textColor="@color/flame_orange"
        android:textSize="16sp"
        android:textStyle="bold" />

    <Button
        android:id="@+id/btnDoneSuccess"
        android:layout_width="match_parent"
        android:layout_height="56dp"
        android:layout_marginTop="48dp"
        android:backgroundTint="@color/primary_accent"
        android:text="Enjoy Your Earned Screen Time →"
        android:textColor="@color/bg_dark"
        android:textSize="16sp"
        android:textStyle="bold" />

</LinearLayout>
"""
write_file("android/app/src/main/res/layout/activity_mission_success.xml", layout_success)

# ==========================================
# 10. LAYOUTS: Remaining layouts
# ==========================================
layout_pedometer = """<?xml version="1.0" encoding="utf-8"?>
<LinearLayout xmlns:android="http://schemas.android.com/apk/res/android"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    android:background="@color/bg_dark"
    android:gravity="center"
    android:orientation="vertical"
    android:padding="32dp">

    <ImageButton
        android:id="@+id/btnBackPedometer"
        android:layout_width="44dp"
        android:layout_height="44dp"
        android:layout_gravity="start"
        android:background="?attr/selectableItemBackgroundBorderless"
        android:src="@android:drawable/ic_menu_revert"
        android:tint="@color/text_primary" />

    <TextView
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:layout_marginTop="32dp"
        android:text="500 Steps Mission"
        android:textColor="@color/text_primary"
        android:textSize="26sp"
        android:textStyle="bold" />

    <TextView
        android:id="@+id/tvStepsCount"
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:layout_marginTop="32dp"
        android:text="0"
        android:textColor="@color/primary_accent"
        android:textSize="80sp"
        android:textStyle="bold" />

    <ProgressBar
        android:id="@+id/pbSteps"
        style="?android:attr/progressBarStyleHorizontal"
        android:layout_width="260dp"
        android:layout_height="12dp"
        android:layout_marginTop="16dp"
        android:max="500"
        android:progress="0"
        android:progressTint="@color/primary_accent" />

    <TextView
        android:id="@+id/tvStepsRemaining"
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:layout_marginTop="16dp"
        android:text="500 steps to earn 10 minutes"
        android:textColor="@color/text_secondary"
        android:textSize="16sp" />

</LinearLayout>
"""
write_file("android/app/src/main/res/layout/activity_pedometer.xml", layout_pedometer)

layout_breathing = """<?xml version="1.0" encoding="utf-8"?>
<LinearLayout xmlns:android="http://schemas.android.com/apk/res/android"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    android:background="@color/bg_dark"
    android:gravity="center"
    android:orientation="vertical"
    android:padding="32dp">

    <ImageButton
        android:id="@+id/btnBackBreathe"
        android:layout_width="44dp"
        android:layout_height="44dp"
        android:layout_gravity="start"
        android:background="?attr/selectableItemBackgroundBorderless"
        android:src="@android:drawable/ic_menu_revert"
        android:tint="@color/text_primary" />

    <TextView
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:layout_marginTop="24dp"
        android:text="Guided 4-7-8 Breathing"
        android:textColor="@color/text_primary"
        android:textSize="24sp"
        android:textStyle="bold" />

    <View
        android:id="@+id/viewBreathingCircle"
        android:layout_width="160dp"
        android:layout_height="160dp"
        android:layout_marginTop="48dp"
        android:background="@color/primary_accent_glow" />

    <TextView
        android:id="@+id/tvBreathePhase"
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:layout_marginTop="48dp"
        android:text="Inhale deeply (4s)"
        android:textColor="@color/text_primary"
        android:textSize="20sp"
        android:textStyle="bold" />

    <TextView
        android:id="@+id/tvBreatheTimer"
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:layout_marginTop="12dp"
        android:text="02:00"
        android:textColor="@color/text_secondary"
        android:textSize="16sp" />

</LinearLayout>
"""
write_file("android/app/src/main/res/layout/activity_breathing.xml", layout_breathing)

layout_reader = """<?xml version="1.0" encoding="utf-8"?>
<ScrollView xmlns:android="http://schemas.android.com/apk/res/android"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    android:background="@color/bg_dark"
    android:fillViewport="true">

    <LinearLayout
        android:layout_width="match_parent"
        android:layout_height="wrap_content"
        android:orientation="vertical"
        android:padding="24dp">

        <RelativeLayout android:layout_width="match_parent" android:layout_height="wrap_content">
            <ImageButton
                android:id="@+id/btnBackReader"
                android:layout_width="44dp"
                android:layout_height="44dp"
                android:background="?attr/selectableItemBackgroundBorderless"
                android:src="@android:drawable/ic_menu_revert"
                android:tint="@color/text_primary" />
            <TextView
                android:id="@+id/tvReaderTimer"
                android:layout_width="wrap_content"
                android:layout_height="wrap_content"
                android:layout_alignParentEnd="true"
                android:text="05:00"
                android:textColor="@color/primary_accent"
                android:textSize="22sp"
                android:textStyle="bold" />
        </RelativeLayout>

        <TextView
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:layout_marginTop="24dp"
            android:text="Focused Reading"
            android:textColor="@color/text_primary"
            android:textSize="26sp"
            android:textStyle="bold" />

        <TextView
            android:id="@+id/tvReaderText"
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:layout_marginTop="20dp"
            android:lineSpacingExtra="6dp"
            android:textColor="@color/text_secondary"
            android:textSize="16sp" />

    </LinearLayout>
</ScrollView>
"""
write_file("android/app/src/main/res/layout/activity_reader.xml", layout_reader)

layout_onboarding = """<?xml version="1.0" encoding="utf-8"?>
<LinearLayout xmlns:android="http://schemas.android.com/apk/res/android"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    android:background="@color/bg_dark"
    android:orientation="vertical"
    android:padding="32dp">

    <!-- Step 1: Problem -->
    <LinearLayout
        android:id="@+id/layoutStep1"
        android:layout_width="match_parent"
        android:layout_height="0dp"
        android:layout_weight="1"
        android:gravity="center"
        android:orientation="vertical">
        <TextView android:layout_width="wrap_content" android:layout_height="wrap_content" android:text="📱" android:textSize="64sp" />
        <TextView android:layout_width="wrap_content" android:layout_height="wrap_content" android:layout_marginTop="24dp" android:text="The 96-Checks Trap" android:textColor="@color/text_primary" android:textSize="26sp" android:textStyle="bold" />
        <TextView android:layout_width="wrap_content" android:layout_height="wrap_content" android:layout_marginTop="12dp" android:gravity="center" android:text="The average person checks their phone 96 times a day and loses over 3.5 hours to passive doomscrolling.\\n\\nUnlock breaks this unconscious reflex." android:textColor="@color/text_secondary" android:textSize="16sp" />
    </LinearLayout>

    <!-- Step 2: Locked Apps -->
    <LinearLayout
        android:id="@+id/layoutStep2"
        android:layout_width="match_parent"
        android:layout_height="0dp"
        android:layout_weight="1"
        android:gravity="center"
        android:orientation="vertical"
        android:visibility="gone">
        <TextView android:layout_width="wrap_content" android:layout_height="wrap_content" android:text="🔒" android:textSize="64sp" />
        <TextView android:layout_width="wrap_content" android:layout_height="wrap_content" android:layout_marginTop="24dp" android:text="Choose Apps to Lock" android:textColor="@color/text_primary" android:textSize="26sp" android:textStyle="bold" />
        <TextView android:layout_width="wrap_content" android:layout_height="wrap_content" android:layout_marginTop="12dp" android:gravity="center" android:text="We have pre-selected Instagram, TikTok, YouTube, X, Snapchat, and Reddit.\\n\\nYou only unlock them after completing a physical or mental mission." android:textColor="@color/text_secondary" android:textSize="16sp" />
    </LinearLayout>

    <!-- Step 3: Daily Limit -->
    <LinearLayout
        android:id="@+id/layoutStep3"
        android:layout_width="match_parent"
        android:layout_height="0dp"
        android:layout_weight="1"
        android:gravity="center"
        android:orientation="vertical"
        android:visibility="gone">
        <TextView android:layout_width="wrap_content" android:layout_height="wrap_content" android:text="⏱️" android:textSize="64sp" />
        <TextView android:layout_width="wrap_content" android:layout_height="wrap_content" android:layout_marginTop="24dp" android:text="Set Daily Screen Goal" android:textColor="@color/text_primary" android:textSize="26sp" android:textStyle="bold" />
        <TextView android:id="@+id/tvGoalValue" android:layout_width="wrap_content" android:layout_height="wrap_content" android:layout_marginTop="12dp" android:text="60 minutes / day" android:textColor="@color/primary_accent" android:textSize="22sp" android:textStyle="bold" />
        <SeekBar android:id="@+id/sbGoalMinutes" android:layout_width="match_parent" android:layout_height="wrap_content" android:layout_marginTop="24dp" android:max="8" android:progress="4" android:progressTint="@color/primary_accent" />
    </LinearLayout>

    <!-- Step 4: Permissions -->
    <LinearLayout
        android:id="@+id/layoutStep4"
        android:layout_width="match_parent"
        android:layout_height="0dp"
        android:layout_weight="1"
        android:gravity="center"
        android:orientation="vertical"
        android:visibility="gone">
        <TextView android:layout_width="wrap_content" android:layout_height="wrap_content" android:text="🛡️" android:textSize="64sp" />
        <TextView android:layout_width="wrap_content" android:layout_height="wrap_content" android:layout_marginTop="24dp" android:text="Grant Permissions" android:textColor="@color/text_primary" android:textSize="26sp" android:textStyle="bold" />
        <Button android:id="@+id/btnGrantOverlay" android:layout_width="match_parent" android:layout_height="wrap_content" android:layout_marginTop="24dp" android:backgroundTint="@color/surface_card" android:text="1. Allow Display Over Apps" android:textColor="@color/text_primary" />
        <Button android:id="@+id/btnGrantAccessibility" android:layout_width="match_parent" android:layout_height="wrap_content" android:layout_marginTop="12dp" android:backgroundTint="@color/surface_card" android:text="2. Enable Accessibility Service" android:textColor="@color/text_primary" />
    </LinearLayout>

    <Button
        android:id="@+id/btnOnboardingNext"
        android:layout_width="match_parent"
        android:layout_height="56dp"
        android:backgroundTint="@color/primary_accent"
        android:text="Continue →"
        android:textColor="@color/bg_dark"
        android:textSize="16sp"
        android:textStyle="bold" />

</LinearLayout>
"""
write_file("android/app/src/main/res/layout/activity_onboarding.xml", layout_onboarding)

layout_stats = """<?xml version="1.0" encoding="utf-8"?>
<ScrollView xmlns:android="http://schemas.android.com/apk/res/android"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    android:background="@color/bg_dark"
    android:fillViewport="true">

    <LinearLayout
        android:layout_width="match_parent"
        android:layout_height="wrap_content"
        android:orientation="vertical"
        android:padding="24dp">

        <RelativeLayout android:layout_width="match_parent" android:layout_height="wrap_content">
            <ImageButton android:id="@+id/btnBackStats" android:layout_width="44dp" android:layout_height="44dp" android:background="?attr/selectableItemBackgroundBorderless" android:src="@android:drawable/ic_menu_revert" android:tint="@color/text_primary" />
            <TextView android:layout_width="wrap_content" android:layout_height="wrap_content" android:layout_centerVertical="true" android:layout_marginStart="52dp" android:text="Your Progress &amp; Stats" android:textColor="@color/text_primary" android:textSize="22sp" android:textStyle="bold" />
        </RelativeLayout>

        <LinearLayout android:layout_width="match_parent" android:layout_height="wrap_content" android:layout_marginTop="24dp" android:background="@color/surface_card" android:orientation="vertical" android:padding="24dp">
            <TextView android:layout_width="wrap_content" android:layout_height="wrap_content" android:text="DOOMSCROLL TIME SAVED THIS WEEK" android:textColor="@color/text_muted" android:textSize="11sp" android:textStyle="bold" />
            <TextView android:id="@+id/tvStatsTotalSaved" android:layout_width="wrap_content" android:layout_height="wrap_content" android:layout_marginTop="8dp" android:text="4h 12m" android:textColor="@color/primary_accent" android:textSize="44sp" android:textStyle="bold" />
        </LinearLayout>

        <LinearLayout android:layout_width="match_parent" android:layout_height="wrap_content" android:layout_marginTop="16dp" android:orientation="horizontal">
            <LinearLayout android:layout_width="0dp" android:layout_height="wrap_content" android:layout_weight="1" android:layout_marginEnd="8dp" android:background="@color/surface_card" android:orientation="vertical" android:padding="16dp">
                <TextView android:layout_width="wrap_content" android:layout_height="wrap_content" android:text="EARNED" android:textColor="@color/text_muted" android:textSize="11sp" android:textStyle="bold" />
                <TextView android:id="@+id/tvStatsTotalEarned" android:layout_width="wrap_content" android:layout_height="wrap_content" android:layout_marginTop="4dp" android:text="45 min" android:textColor="@color/text_primary" android:textSize="22sp" android:textStyle="bold" />
            </LinearLayout>
            <LinearLayout android:layout_width="0dp" android:layout_height="wrap_content" android:layout_weight="1" android:layout_marginStart="8dp" android:background="@color/surface_card" android:orientation="vertical" android:padding="16dp">
                <TextView android:layout_width="wrap_content" android:layout_height="wrap_content" android:text="MISSIONS DONE" android:textColor="@color/text_muted" android:textSize="11sp" android:textStyle="bold" />
                <TextView android:id="@+id/tvStatsMissionsDone" android:layout_width="wrap_content" android:layout_height="wrap_content" android:layout_marginTop="4dp" android:text="3" android:textColor="@color/text_primary" android:textSize="22sp" android:textStyle="bold" />
            </LinearLayout>
        </LinearLayout>
    </LinearLayout>
</ScrollView>
"""
write_file("android/app/src/main/res/layout/activity_stats.xml", layout_stats)

layout_settings = """<?xml version="1.0" encoding="utf-8"?>
<LinearLayout xmlns:android="http://schemas.android.com/apk/res/android"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    android:background="@color/bg_dark"
    android:orientation="vertical"
    android:padding="24dp">

    <RelativeLayout android:layout_width="match_parent" android:layout_height="wrap_content">
        <ImageButton android:id="@+id/btnBackSettings" android:layout_width="44dp" android:layout_height="44dp" android:background="?attr/selectableItemBackgroundBorderless" android:src="@android:drawable/ic_menu_revert" android:tint="@color/text_primary" />
        <TextView android:layout_width="wrap_content" android:layout_height="wrap_content" android:layout_centerVertical="true" android:layout_marginStart="52dp" android:text="Settings" android:textColor="@color/text_primary" android:textSize="22sp" android:textStyle="bold" />
    </RelativeLayout>

    <LinearLayout android:layout_width="match_parent" android:layout_height="wrap_content" android:layout_marginTop="24dp" android:background="@color/surface_card" android:orientation="vertical" android:padding="20dp">
        <RelativeLayout android:layout_width="match_parent" android:layout_height="wrap_content">
            <TextView android:layout_width="wrap_content" android:layout_height="wrap_content" android:text="Lock Schedule (9 AM - 11 PM)" android:textColor="@color/text_primary" android:textSize="16sp" android:textStyle="bold" />
            <Switch android:id="@+id/swScheduleLock" android:layout_width="wrap_content" android:layout_height="wrap_content" android:layout_alignParentEnd="true" />
        </RelativeLayout>
        <TextView android:layout_width="wrap_content" android:layout_height="wrap_content" android:layout_marginTop="8dp" android:text="Automatically exempt apps outside active focus hours." android:textColor="@color/text_muted" android:textSize="13sp" />
    </LinearLayout>

</LinearLayout>
"""
write_file("android/app/src/main/res/layout/activity_settings.xml", layout_settings)

layout_paywall = """<?xml version="1.0" encoding="utf-8"?>
<ScrollView xmlns:android="http://schemas.android.com/apk/res/android"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    android:background="@color/bg_dark"
    android:fillViewport="true">

    <LinearLayout
        android:layout_width="match_parent"
        android:layout_height="wrap_content"
        android:gravity="center"
        android:orientation="vertical"
        android:padding="32dp">

        <ImageButton android:id="@+id/btnClosePaywall" android:layout_width="40dp" android:layout_height="40dp" android:layout_gravity="end" android:background="?attr/selectableItemBackgroundBorderless" android:src="@android:drawable/ic_menu_close_clear_cancel" android:tint="@color/text_primary" />
        <TextView android:layout_width="wrap_content" android:layout_height="wrap_content" android:text="👑" android:textSize="54sp" />
        <TextView android:layout_width="wrap_content" android:layout_height="wrap_content" android:layout_marginTop="16dp" android:text="Unlock Pro" android:textColor="@color/text_primary" android:textSize="32sp" android:textStyle="bold" />
        <TextView android:layout_width="wrap_content" android:layout_height="wrap_content" android:layout_marginTop="8dp" android:text="Take absolute control of your dopamine." android:textColor="@color/text_secondary" android:textSize="15sp" />

        <Button android:id="@+id/btnSubscribeAnnual" android:layout_width="match_parent" android:layout_height="64dp" android:layout_marginTop="36dp" android:backgroundTint="@color/primary_accent" android:text="Start 7-Day Free Trial\\n$29.99 / year ($2.50/mo)" android:textColor="@color/bg_dark" android:textStyle="bold" />
        <Button android:id="@+id/btnSubscribeMonthly" android:layout_width="match_parent" android:layout_height="52dp" android:layout_marginTop="12dp" android:backgroundTint="@color/surface_card" android:text="$4.99 / month" android:textColor="@color/text_primary" />
    </LinearLayout>
</ScrollView>
"""
write_file("android/app/src/main/res/layout/activity_paywall.xml", layout_paywall)

# ==========================================
# 11. AndroidManifest.xml (Complete)
# ==========================================
manifest_xml = """<?xml version="1.0" encoding="utf-8"?>
<manifest xmlns:android="http://schemas.android.com/apk/res/android"
    xmlns:tools="http://schemas.android.com/tools"
    package="com.habitlock.unlock">

    <!-- Permissions required for App Blocking and Habit Verification -->
    <uses-permission android:name="android.permission.PACKAGE_USAGE_STATS" tools:ignore="ProtectedPermissions" />
    <uses-permission android:name="android.permission.SYSTEM_ALERT_WINDOW" />
    <uses-permission android:name="android.permission.FOREGROUND_SERVICE" />
    <uses-permission android:name="android.permission.FOREGROUND_SERVICE_SPECIAL_USE" />
    <uses-permission android:name="android.permission.RECEIVE_BOOT_COMPLETED" />
    <uses-permission android:name="android.permission.POST_NOTIFICATIONS" />
    <uses-permission android:name="android.permission.CAMERA" />
    <uses-permission android:name="android.permission.ACTIVITY_RECOGNITION" />
    <uses-permission android:name="android.permission.VIBRATE" />

    <uses-feature android:name="android.hardware.camera" android:required="false" />
    <uses-feature android:name="android.hardware.camera.front" android:required="false" />

    <application
        android:name=".UnlockApplication"
        android:allowBackup="false"
        android:dataExtractionRules="@xml/data_extraction_rules"
        android:fullBackupContent="false"
        android:icon="@mipmap/ic_launcher"
        android:label="@string/app_name"
        android:roundIcon="@mipmap/ic_launcher_round"
        android:supportsRtl="true"
        android:theme="@style/Theme.HabitLock">

        <!-- Main Dashboard Activity -->
        <activity
            android:name=".MainActivity"
            android:exported="true"
            android:launchMode="singleTop">
            <intent-filter>
                <action android:name="android.intent.action.MAIN" />
                <category android:name="android.intent.category.LAUNCHER" />
            </intent-filter>
        </activity>

        <activity android:name=".ui.OnboardingActivity" android:exported="false" />
        <activity android:name=".ui.MissionPickerActivity" android:exported="false" />
        <activity android:name=".ui.CameraPoseActivity" android:exported="false" android:screenOrientation="portrait" />
        <activity android:name=".ui.PedometerActivity" android:exported="false" />
        <activity android:name=".ui.BreathingActivity" android:exported="false" />
        <activity android:name=".ui.ReaderActivity" android:exported="false" />
        <activity android:name=".ui.MissionSuccessActivity" android:exported="false" />
        <activity android:name=".ui.StatsActivity" android:exported="false" />
        <activity android:name=".ui.SettingsActivity" android:exported="false" />
        <activity android:name=".ui.PaywallActivity" android:exported="false" />

        <!-- Full-Screen Lock Overlay Shield Activity -->
        <activity
            android:name=".service.LockShieldActivity"
            android:exported="false"
            android:excludeFromRecents="true"
            android:launchMode="singleInstance"
            android:theme="@style/Theme.HabitLock.ShieldOverlay" />

        <!-- Accessibility Service to detect foreground app launch and enforce lock -->
        <service
            android:name=".service.AppLockAccessibilityService"
            android:permission="android.permission.BIND_ACCESSIBILITY_SERVICE"
            android:exported="true">
            <intent-filter>
                <action android:name="android.accessibilityservice.AccessibilityService" />
            </intent-filter>
            <meta-data
                android:name="android.accessibilityservice"
                android:resource="@xml/accessibility_service_config" />
        </service>

        <!-- Foreground Service -->
        <service
            android:name=".service.LockOverlayService"
            android:exported="false"
            android:foregroundServiceType="specialUse" />

    </application>

</manifest>
"""
write_file("android/app/src/main/AndroidManifest.xml", manifest_xml)

print("Part 3 (Resources & Manifest): Generated successfully!")
