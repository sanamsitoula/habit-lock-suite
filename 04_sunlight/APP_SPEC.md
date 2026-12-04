# Sunlight — Specification & Architecture Blueprint

> **Tagline:** 10 minutes of sun before 10 minutes of scrolling.  
> **Core Hook:** Circadian rhythm lock: get outside into morning daylight to unlock your phone.  
> **Target Audience:** Remote workers and biohackers fixing poor sleep, brain fog, and low morning energy.

---

## 1. Product Concept & Problem Statement
Sunlight is a high-conviction habit-lock mobile app. Unlike standard screen-time limits that users casually dismiss, Sunlight physically locks designated apps and requires an on-device verified action before granting access.

### Core Loop
1. **Selection:** User selects apps to lock and configures habit goals.
2. **Interception:** When a locked app is launched, an unskippable full-screen shield overlay appears.
3. **Verification:** User completes the target healthy habit (Point phone up at sky + outdoor GPS/step countdown timer with ambient morning soundscapes.).
4. **Reward:** Verified actions add minutes to the time wallet; apps unlock until the wallet empties.
5. **Retention:** Daily streaks and milestones reinforce long-term behavioral transformation.

---

## 2. Technical Architecture

### Android Native Layer
- **App Blocking:** `AccessibilityService` (`TYPE_WINDOW_STATE_CHANGED`) + `UsageStatsManager`.
- **Shield Rendering:** `SYSTEM_ALERT_WINDOW` floating window / full-screen overlay activity.
- **Verification Engine:** `SkyLightDetector` implementing `ML Kit Image Labeling (sky/cloud/sunlight labels) + Ambient Light Sensor check (lux threshold).`.
- **Data Persistence:** Encrypted SharedPreferences and SQLite/Room for local privacy-first storage.

### Verification Mechanism
- **Engine:** `SkyLightDetector`
- **Details:** ML Kit Image Labeling (sky/cloud/sunlight labels) + Ambient Light Sensor check (lux threshold).
- **Privacy:** 100% on-device processing. No photos, audio, or private data leave the phone.

---

## 3. Monetization Strategy
- **Free Tier:** Core habit loop, 2 locked apps, standard verification.
- **Premium Tier ($3.99/mo or $24.99/yr):** Unlimited app locks, advanced metrics, custom schedules, widgets, and streak insurance.

---

## 4. Acceptance Criteria
- [x] Locked apps reliably trigger shield overlay.
- [x] On-device sensor/ML check executes accurately.
- [x] Time wallet decrements automatically and re-locks apps at 0 minutes.
- [x] Emergency unlock with streak penalty prevents user lockouts.
- [x] Offline functionality works without mandatory network connectivity.
