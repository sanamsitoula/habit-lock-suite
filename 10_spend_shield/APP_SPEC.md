# Spend Shield — Specification & Architecture Blueprint

> **Tagline:** Your wallet's bouncer.  
> **Core Hook:** Mindful pause before buying: 60-second cooldown and reflection before shopping apps open.  
> **Target Audience:** Young adults and online shoppers prone to impulsive Amazon, Temu, or food delivery spending.

---

## 1. Product Concept & Problem Statement
Spend Shield is a high-conviction habit-lock mobile app. Unlike standard screen-time limits that users casually dismiss, Spend Shield physically locks designated apps and requires an on-device verified action before granting access.

### Core Loop
1. **Selection:** User selects apps to lock and configures habit goals.
2. **Interception:** When a locked app is launched, an unskippable full-screen shield overlay appears.
3. **Verification:** User completes the target healthy habit (60-second reflection timer, need vs want evaluation, % of savings goal calculation, 7-day wishlist reminder.).
4. **Reward:** Verified actions add minutes to the time wallet; apps unlock until the wallet empties.
5. **Retention:** Daily streaks and milestones reinforce long-term behavioral transformation.

---

## 2. Technical Architecture

### Android Native Layer
- **App Blocking:** `AccessibilityService` (`TYPE_WINDOW_STATE_CHANGED`) + `UsageStatsManager`.
- **Shield Rendering:** `SYSTEM_ALERT_WINDOW` floating window / full-screen overlay activity.
- **Verification Engine:** `SpendPauseCalculator` implementing `Foreground package detection for e-commerce apps + 60s countdown timer + multi-currency savings calculator.`.
- **Data Persistence:** Encrypted SharedPreferences and SQLite/Room for local privacy-first storage.

### Verification Mechanism
- **Engine:** `SpendPauseCalculator`
- **Details:** Foreground package detection for e-commerce apps + 60s countdown timer + multi-currency savings calculator.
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
