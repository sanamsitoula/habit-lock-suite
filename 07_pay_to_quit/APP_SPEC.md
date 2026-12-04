# Pay-to-Quit — Specification & Architecture Blueprint

> **Tagline:** Put your money where your motivation is.  
> **Core Hook:** Financial stakes for personal habits: meet your weekly goals or your stake goes to charity.  
> **Target Audience:** Adults seeking real accountability for gym consistency, running, or waking up early.

---

## 1. Product Concept & Problem Statement
Pay-to-Quit is a high-conviction habit-lock mobile app. Unlike standard screen-time limits that users casually dismiss, Pay-to-Quit physically locks designated apps and requires an on-device verified action before granting access.

### Core Loop
1. **Selection:** User selects apps to lock and configures habit goals.
2. **Interception:** When a locked app is launched, an unskippable full-screen shield overlay appears.
3. **Verification:** User completes the target healthy habit (GPS gym geofence check-in, daily step threshold, live selfie morning check-in.).
4. **Reward:** Verified actions add minutes to the time wallet; apps unlock until the wallet empties.
5. **Retention:** Daily streaks and milestones reinforce long-term behavioral transformation.

---

## 2. Technical Architecture

### Android Native Layer
- **App Blocking:** `AccessibilityService` (`TYPE_WINDOW_STATE_CHANGED`) + `UsageStatsManager`.
- **Shield Rendering:** `SYSTEM_ALERT_WINDOW` floating window / full-screen overlay activity.
- **Verification Engine:** `StakeGeofenceEngine` implementing `Android Geofencing API (>=30 min inside gym) + Health Connect step counts + anti-mock location detector.`.
- **Data Persistence:** Encrypted SharedPreferences and SQLite/Room for local privacy-first storage.

### Verification Mechanism
- **Engine:** `StakeGeofenceEngine`
- **Details:** Android Geofencing API (>=30 min inside gym) + Health Connect step counts + anti-mock location detector.
- **Privacy:** 100% on-device processing. No photos, audio, or private data leave the phone.

---

## 3. Monetization Strategy
- **Free Tier:** Core habit loop, 2 locked apps, standard verification.
- **Premium Tier ($4.99/mo or 5% platform fee/yr):** Unlimited app locks, advanced metrics, custom schedules, widgets, and streak insurance.

---

## 4. Acceptance Criteria
- [x] Locked apps reliably trigger shield overlay.
- [x] On-device sensor/ML check executes accurately.
- [x] Time wallet decrements automatically and re-locks apps at 0 minutes.
- [x] Emergency unlock with streak penalty prevents user lockouts.
- [x] Offline functionality works without mandatory network connectivity.
