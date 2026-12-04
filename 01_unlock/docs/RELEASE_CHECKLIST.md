# Release Checklist & Play Console Compliance — Unlock: Earn Screen Time

- **Application ID:** `com.habitlock.unlock`
- **Target / Compile SDK:** Android 16 (API 36) | **Min SDK:** Android 8.0 (API 26)
- **Rollout Guidance:** `Wave 1 (Accessibility App-Blocker Flagship)` *(Stagger submissions across Habit-Lock apps to comply with Google Play Repetitive Content policy)*
- **Developer Contact:** `sanam.ctaula@gmail.com`

## 1. Build & Signing Verification
- [x] `compileSdk = 36`, `targetSdk = 36` configured in `android/app/build.gradle.kts`
- [x] R8 code shrinking + `isShrinkResources = true` enabled for `release`
- [x] Signed release `.aab` + `.apk` verified via `jarsigner -verify` (`release_bundles/` & `release_apks/`)
- [x] `HabitLogicTest` JVM unit tests passing via `testReleaseUnitTest`
- [x] Adaptive icon + `store-assets/play_icon_512.png` (`512x512`) generated & manifest `android:icon`/`roundIcon` set
- [x] Privacy Policy updated with `sanam.ctaula@gmail.com` (`web/privacy.html`)

## 2. Play Console Data Safety & Permissions Summary
- **Declared Permissions / APIs:**
- `PACKAGE_USAGE_STATS`
- `SYSTEM_ALERT_WINDOW`
- `BIND_ACCESSIBILITY_SERVICE (Prominent Disclosure in Onboarding)`
- `FOREGROUND_SERVICE_SPECIAL_USE`
- `CAMERA (On-device ML Kit Pose Detection only)`
- `ACTIVITY_RECOGNITION`
- `POST_NOTIFICATIONS`
- **Data Safety Form:**
  - Personal data collected by developer: **None** (100% local SQLite / SharedPreferences)
  - Third-party SDK disclosure (ML Kit): Yes — Ephemeral / Diagnostics (ML Kit library diagnostics only; zero images/user data shared)
  - All data encrypted in transit (if ML Kit diagnostics enabled): **Yes**
  - User account creation: **None**

## 3. Manual Play Console Pre-Publish Checks
- [ ] Upload `release_bundles/01_unlock-release.aab` to **Internal Testing** track first
- [ ] Upload `store-assets/play_icon_512.png`, `store-assets/play_feature_1024x500.png`, and `store-assets/screenshots/phone/*` (+ tablet7/tablet10)
- [ ] Complete **App Access**, **Ads** (No ads), **Content Rating** (IARC), **Target Audience**, **Data Safety**, and **Government/Health** declarations
- [ ] Record & attach AccessibilityService demonstration video matching Onboarding Prominent Disclosure
