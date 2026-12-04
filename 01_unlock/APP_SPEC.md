# Unlock — Specification & Architecture Blueprint

> **Tagline:** Scroll after you've earned it.  
> **Core Hook:** Earn your screen time through verified healthy habits.  
> **Target Audience:** Doomscrollers aged 16–35 looking to cut screen time without quitting social media.

---

## 1. Product Concept & Problem Statement
Unlock is a high-conviction habit-lock mobile app. Unlike standard screen-time limits that users casually dismiss, Unlock physically locks designated apps and requires an on-device verified action before granting access.

### Core Loop
1. **Selection:** User selects apps to lock and configures habit goals.
2. **Interception:** When a locked app is launched, an unskippable full-screen shield overlay appears.
3. **Verification:** User completes the target healthy habit (Squats (20 reps with hip-knee depth check), Push-ups (10 reps), 500 Steps, 5-min Focused Reading.).
4. **Reward:** Verified actions add minutes to the time wallet; apps unlock until the wallet empties.
5. **Retention:** Daily streaks and milestones reinforce long-term behavioral transformation.

---

## 2. Technical Architecture

### Android Native Layer
- **App Blocking:** `AccessibilityService` (`TYPE_WINDOW_STATE_CHANGED`) + `UsageStatsManager`.
- **Shield Rendering:** `SYSTEM_ALERT_WINDOW` floating window / full-screen overlay activity.
- **Verification Engine:** `PoseMissionDetector` implementing `Google ML Kit Pose Detection on-device front camera rep counting + pedometer step counter.`.
- **Data Persistence:** Encrypted SharedPreferences and SQLite/Room for local privacy-first storage.

### Verification Mechanism
- **Engine:** `PoseMissionDetector`
- **Details:** Google ML Kit Pose Detection on-device front camera rep counting + pedometer step counter.
- **Privacy:** 100% on-device processing. No photos, audio, or private data leave the phone.

---

## 3. Monetization Strategy
- **Free Tier:** Core habit loop, 2 locked apps, standard verification.
- **Premium Tier ($4.99/mo or $29.99/yr):** Unlimited app locks, advanced metrics, custom schedules, widgets, and streak insurance.

---

## 4. Acceptance Criteria
- [x] Locked apps reliably trigger shield overlay.
- [x] On-device sensor/ML check executes accurately.
- [x] Time wallet decrements automatically and re-locks apps at 0 minutes.
- [x] Emergency unlock with streak penalty prevents user lockouts.
- [x] Offline functionality works without mandatory network connectivity.
