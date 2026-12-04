# HydroLock — Launch Day Checklist (Today)

## 1. Android Release Packaging
- [x] All 6 Activities implemented (`MainActivity`, `DrinkCheckActivity`, `OnboardingActivity`, `HistoryActivity`, `SettingsActivity`, `PaywallActivity`).
- [x] Two-Stage Computer Vision Engine (`WaterPhotoVerifier.kt`) running on-device ML Kit image labeling.
- [x] Exact interval alarm scheduler (`WaterReminderAlarmManager.kt`).
- [x] Accessibility service overlay blocker (`AppLockAccessibilityService.kt`).
- [x] SQLite database helper (`HydroDatabaseHelper.kt`) for drink logs.
- [x] Vector drawables and Material 3 theme configured.
- [x] Permissions declared in `AndroidManifest.xml`.

## 2. Google Play Console Submission
- [ ] Sign in to Google Play Console.
- [ ] Create New App: `HydroLock: Drink Water to Unlock`.
- [ ] Copy listing metadata from `PLAY_STORE_LISTING.md`.
- [ ] Provide Privacy Policy URL: `https://habitlock.app/hydrolock/privacy.html`.
- [ ] Declare Permissions:
  - Accessibility Service: declare purpose as "Digital wellbeing app lock enforcement".
  - Camera: declare purpose as "On-device container and liquid verification".

## 3. Web & Landing Page Launch
- [x] Master landing page (`web/index.html`) with Apple Cupertino design.
- [x] Interactive liquid-wave bottle simulator active.
- [x] Dynamic hydration formula calculator active.
- [x] Privacy Policy (`web/privacy.html`) published.
- [x] Terms of Service (`web/terms.html`) published.
