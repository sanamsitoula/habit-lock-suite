# Launch Checklist — App 01: Unlock

## Phase 1: Local Device Verification
- [ ] Install debug APK: `cd android && ./gradlew assembleDebug`
- [ ] Test Onboarding flow (4 slides, goal slider, permission prompts)
- [ ] Grant Accessibility Service permission in Settings
- [ ] Grant Display Over Other Apps (Overlay) permission
- [ ] Test 20 Squats mission with front camera (verify ML Kit green skeleton overlay & rep counter)
- [ ] Test 500 Steps mission with pedometer
- [ ] Test 2-min Guided Breathing animation and haptics
- [ ] Open Instagram or TikTok with empty wallet (verify LockShield blocks immediately)
- [ ] Test Emergency Unlock (60s timer and confirmation typing)

## Phase 2: Google Play Console Prep
- [ ] Package name verified: `com.habitlock.unlock`
- [ ] Store listing copy copied from `PLAY_STORE_LISTING.md`
- [ ] Data Safety Form:
  - Camera: Used on-device only, NO data collected or shared.
  - Accessibility API: Used solely to detect foreground app packages for app-locking function.
- [ ] Target SDK: Android 15 (API 35)

## Phase 3: Web Storefront Deployment
- [ ] Host `web/` static files (Vercel / Cloudflare Pages / GitHub Pages)
- [ ] Check responsive layout on mobile viewport
- [ ] Verify interactive iPhone simulator and screen-time savings calculator
