# Buddy Alarm — Specification & Architecture Blueprint

> **Tagline:** Don't let your friend down.  
> **Core Hook:** Social wake squad: alarm only shuts off with live selfie and whole squad wakes up together.  
> **Target Audience:** Gym buddies, couples, roommates, and students who struggle with solo alarm snoozing.

---

## 1. Product Concept & Problem Statement
Buddy Alarm is a high-conviction habit-lock mobile app. Unlike standard screen-time limits that users casually dismiss, Buddy Alarm physically locks designated apps and requires an on-device verified action before granting access.

### Core Loop
1. **Selection:** User selects apps to lock and configures habit goals.
2. **Interception:** When a locked app is launched, an unskippable full-screen shield overlay appears.
3. **Verification:** User completes the target healthy habit (Live eyes-open selfie verification, real-time squad wall broadcast, anti-snooze group accountability.).
4. **Reward:** Verified actions add minutes to the time wallet; apps unlock until the wallet empties.
5. **Retention:** Daily streaks and milestones reinforce long-term behavioral transformation.

---

## 2. Technical Architecture

### Android Native Layer
- **App Blocking:** `AccessibilityService` (`TYPE_WINDOW_STATE_CHANGED`) + `UsageStatsManager`.
- **Shield Rendering:** `SYSTEM_ALERT_WINDOW` floating window / full-screen overlay activity.
- **Verification Engine:** `SquadAlarmDetector` implementing `ML Kit Face Detection (confirms face present and eyeOpenProbability > 0.75) + full-screen AlarmManager.`.
- **Data Persistence:** Encrypted SharedPreferences and SQLite/Room for local privacy-first storage.

### Verification Mechanism
- **Engine:** `SquadAlarmDetector`
- **Details:** ML Kit Face Detection (confirms face present and eyeOpenProbability > 0.75) + full-screen AlarmManager.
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
