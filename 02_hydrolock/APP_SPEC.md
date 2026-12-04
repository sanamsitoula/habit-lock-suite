# HydroLock — Specification & Architecture Blueprint

> **Tagline:** Your phone stays thirsty until you drink.  
> **Core Hook:** Hydration lock: apps lock if you ignore your water reminder.  
> **Target Audience:** Desk workers, students, and athletes who chronically forget to hydrate during high-focus hours.

---

## 1. Product Concept & Problem Statement
HydroLock is a high-conviction habit-lock mobile app. Unlike standard screen-time limits that users casually dismiss, HydroLock physically locks designated apps and requires an on-device verified action before granting access.

### Core Loop
1. **Selection:** User selects apps to lock and configures habit goals.
2. **Interception:** When a locked app is launched, an unskippable full-screen shield overlay appears.
3. **Verification:** User completes the target healthy habit (Live 2-stage photo check (before drink and after drink within 3 minutes) confirming water level drop.).
4. **Reward:** Verified actions add minutes to the time wallet; apps unlock until the wallet empties.
5. **Retention:** Daily streaks and milestones reinforce long-term behavioral transformation.

---

## 2. Technical Architecture

### Android Native Layer
- **App Blocking:** `AccessibilityService` (`TYPE_WINDOW_STATE_CHANGED`) + `UsageStatsManager`.
- **Shield Rendering:** `SYSTEM_ALERT_WINDOW` floating window / full-screen overlay activity.
- **Verification Engine:** `WaterPhotoVerifier` implementing `CameraX + ML Kit Image Labeling (detects bottle/glass/cup) + image diff analysis score.`.
- **Data Persistence:** Encrypted SharedPreferences and SQLite/Room for local privacy-first storage.

### Verification Mechanism
- **Engine:** `WaterPhotoVerifier`
- **Details:** CameraX + ML Kit Image Labeling (detects bottle/glass/cup) + image diff analysis score.
- **Privacy:** 100% on-device processing. No photos, audio, or private data leave the phone.

---

## 3. Monetization Strategy
- **Free Tier:** Core habit loop, 2 locked apps, standard verification.
- **Premium Tier ($2.99/mo or $19.99/yr):** Unlimited app locks, advanced metrics, custom schedules, widgets, and streak insurance.

---

## 4. Acceptance Criteria
- [x] Locked apps reliably trigger shield overlay.
- [x] On-device sensor/ML check executes accurately.
- [x] Time wallet decrements automatically and re-locks apps at 0 minutes.
- [x] Emergency unlock with streak penalty prevents user lockouts.
- [x] Offline functionality works without mandatory network connectivity.
