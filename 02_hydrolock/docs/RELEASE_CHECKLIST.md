# Release Checklist & Play Console Compliance — HydroLock: Drink Water First

- **Application ID:** `com.habitlock.hydrolock`
- **Target / Compile SDK:** Android 16 (API 36) | **Min SDK:** Android 8.0 (API 26)
- **Rollout Guidance:** `Wave 2` *(Stagger submissions across Habit-Lock apps to comply with Google Play Repetitive Content policy)*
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
- `CAMERA (On-device ML Kit bottle/cup classification only)`
- `SCHEDULE_EXACT_ALARM`
- `POST_NOTIFICATIONS`
- `RECEIVE_BOOT_COMPLETED`
- **Data Safety Form:**
  - Personal data collected by developer: **None** (100% local SQLite / SharedPreferences)
  - Third-party SDK disclosure (ML Kit): Yes — Ephemeral / Diagnostics (ML Kit library diagnostics only; zero images/user data shared)
  - All data encrypted in transit (if ML Kit diagnostics enabled): **Yes**
  - User account creation: **None**

## 3. Manual Play Console Pre-Publish Checks
- [ ] Upload `release_bundles/02_hydrolock-release.aab` to **Internal Testing** track first
- [ ] Upload `store-assets/play_icon_512.png`, `store-assets/play_feature_1024x500.png`, and `store-assets/screenshots/phone/*` (+ tablet7/tablet10)
- [ ] Complete **App Access**, **Ads** (No ads), **Content Rating** (IARC), **Target Audience**, **Data Safety**, and **Government/Health** declarations
- [ ] Confirm zero AccessibilityService / USE_EXACT_ALARM / unintegrated billing claims
