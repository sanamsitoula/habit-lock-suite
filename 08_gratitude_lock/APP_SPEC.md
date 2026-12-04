# Gratitude Lock — Specification & Architecture Blueprint

> **Tagline:** Begin every day noticing what's good.  
> **Core Hook:** Mindful unlock: write 3 things you're grateful for before scrolling social feeds.  
> **Target Audience:** Wellness seekers, journalers, and anyone seeking daily mental peace over anxiety feeds.

---

## 1. Product Concept & Problem Statement
Gratitude Lock is a high-conviction habit-lock mobile app. Unlike standard screen-time limits that users casually dismiss, Gratitude Lock physically locks designated apps and requires an on-device verified action before granting access.

### Core Loop
1. **Selection:** User selects apps to lock and configures habit goals.
2. **Interception:** When a locked app is launched, an unskippable full-screen shield overlay appears.
3. **Verification:** User completes the target healthy habit (3 gratitude prompts (min 3 words each) with rotating cues, optional mood emoji and voice note.).
4. **Reward:** Verified actions add minutes to the time wallet; apps unlock until the wallet empties.
5. **Retention:** Daily streaks and milestones reinforce long-term behavioral transformation.

---

## 2. Technical Architecture

### Android Native Layer
- **App Blocking:** `AccessibilityService` (`TYPE_WINDOW_STATE_CHANGED`) + `UsageStatsManager`.
- **Shield Rendering:** `SYSTEM_ALERT_WINDOW` floating window / full-screen overlay activity.
- **Verification Engine:** `GratitudeValidator` implementing `Natural language text validator (word count, anti-repetition check) + BiometricPrompt lock for journal.`.
- **Data Persistence:** Encrypted SharedPreferences and SQLite/Room for local privacy-first storage.

### Verification Mechanism
- **Engine:** `GratitudeValidator`
- **Details:** Natural language text validator (word count, anti-repetition check) + BiometricPrompt lock for journal.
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
