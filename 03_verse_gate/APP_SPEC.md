# Verse Gate — Specification & Architecture Blueprint

> **Tagline:** Start your day in the Word, not the feed.  
> **Core Hook:** Morning Scripture gate: recite daily Bible verse aloud to unlock your apps.  
> **Target Audience:** Christians and spiritual seekers looking to put God first in the morning before social media notifications.

---

## 1. Product Concept & Problem Statement
Verse Gate is a high-conviction habit-lock mobile app. Unlike standard screen-time limits that users casually dismiss, Verse Gate physically locks designated apps and requires an on-device verified action before granting access.

### Core Loop
1. **Selection:** User selects apps to lock and configures habit goals.
2. **Interception:** When a locked app is launched, an unskippable full-screen shield overlay appears.
3. **Verification:** User completes the target healthy habit (Recite verse aloud or arrange word tiles with spaced repetition (KJV, WEB translations).).
4. **Reward:** Verified actions add minutes to the time wallet; apps unlock until the wallet empties.
5. **Retention:** Daily streaks and milestones reinforce long-term behavioral transformation.

---

## 2. Technical Architecture

### Android Native Layer
- **App Blocking:** `AccessibilityService` (`TYPE_WINDOW_STATE_CHANGED`) + `UsageStatsManager`.
- **Shield Rendering:** `SYSTEM_ALERT_WINDOW` floating window / full-screen overlay activity.
- **Verification Engine:** `VerseSpeechMatcher` implementing `Android SpeechRecognizer on-device transcript + fuzzy word matching algorithm (>=85% accuracy).`.
- **Data Persistence:** Encrypted SharedPreferences and SQLite/Room for local privacy-first storage.

### Verification Mechanism
- **Engine:** `VerseSpeechMatcher`
- **Details:** Android SpeechRecognizer on-device transcript + fuzzy word matching algorithm (>=85% accuracy).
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
