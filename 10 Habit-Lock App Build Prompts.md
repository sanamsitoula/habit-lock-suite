# 10 Habit-Lock App Build Prompts

Oct 13, 2026 · @San

## How to use these prompts

Each app below has one self-contained prompt. Copy a whole prompt into your AI app builder (Claude Code, Cursor, Lovable, Bolt, FlutterFlow AI, etc.) to start that app's project. Build one app at a time, and ship the MVP before adding extras.

Every prompt follows the same core pattern Erly uses: **a lock on something the user wants, a small verified good action to open it, and a streak that makes them come back.**

### Shared tech defaults (already written into every prompt)

| Need | iOS | Android |
| --- | --- | --- |
| Cross-platform framework | Flutter or React Native (Expo) | same |
| Blocking other apps | Screen Time API: FamilyControls, ManagedSettings, DeviceActivity (needs Apple's Family Controls entitlement) | UsageStatsManager + AccessibilityService + overlay permission |
| Loud alarms | AlarmKit (iOS 26+), critical notifications as fallback | AlarmManager exact alarms + full-screen intent |
| Counting reps with camera | Apple Vision body pose | Google ML Kit Pose Detection |
| Speech check | SFSpeechRecognizer (on-device) | SpeechRecognizer |
| Image check | Core ML / Vision classifier | ML Kit Image Labeling |
| Backend | Supabase or Firebase (auth, database, push) | same |
| Subscriptions | RevenueCat | same |
| Analytics | PostHog or Firebase Analytics | same |

### Before you start

- Apply for Apple's **Family Controls entitlement** early for any app that blocks apps (#1, #2, #4, #5, #6, #8). Approval can take weeks.
- Do all camera and speech checks **on the device**, not on a server. It is faster, works offline, and is a strong privacy selling point.
- Always include an **emergency unlock** (for example, a 60-second wait plus typing a sentence). Without it, app stores may reject you and users will uninstall in frustration.
- Pricing used in every prompt: free tier with core loop, Premium at about $4.99/month or $29.99/year with a 7-day free trial. Adjust for your market.

## 1. Unlock — Earn Your Screen Time

**Hook:** "Scroll after you've earned it." Biggest market of the ten.

```text
You are a senior mobile engineer and product designer. Build a production-ready MVP of a cross-platform mobile app called "Unlock" (iOS + Android) using Flutter (or React Native/Expo if preferred), with Supabase as the backend and RevenueCat for subscriptions.

APP CONCEPT
Unlock blocks distracting apps (Instagram, TikTok, YouTube, X, Snapchat, games — user chooses) and only unblocks them after the user completes a short healthy "mission". Each completed mission earns a set amount of screen time (e.g. 15 minutes). Tagline: "Scroll after you've earned it."

TARGET USERS
Ages 16–35 who feel addicted to their phone and want less doomscrolling without quitting social media completely.

CORE LOOP
1. User picks apps to lock and a daily free allowance (default 0–15 min).
2. When they open a locked app, a full-screen "Locked" shield appears.
3. Shield offers missions. Completing one adds earned minutes to a time wallet.
4. Apps unlock until the wallet runs out, then lock again.
5. Streaks and stats reward staying under their goal.

MISSIONS (MVP)
- Squats: 20 reps, counted with the front camera using on-device pose detection (Apple Vision / ML Kit Pose). Require full body in frame; count a rep only when hip drops below knee level then returns.
- Push-ups: 10 reps, same pose approach.
- Walk: 500 steps, using HealthKit / Google Fit / device pedometer.
- Read: 5 minutes in a built-in reader of short articles or a timer while the phone stays face-down (accelerometer check).
- Breathe: 2-minute guided breathing animation (no verification, gives fewer minutes).
Each mission has a configurable reward (minutes earned) and difficulty.

APP BLOCKING
- iOS: FamilyControls (FamilyActivityPicker to choose apps), ManagedSettings shields, DeviceActivity monitor extension to track usage and re-lock when the wallet hits zero. Custom ShieldConfiguration extension with app branding and a button "Earn time in Unlock".
- Android: UsageStatsManager to detect foreground app, AccessibilityService + SYSTEM_ALERT_WINDOW overlay to show the lock screen; foreground service to keep it running. Clear permission onboarding with explanations.

SCREENS
1. Onboarding (4 screens): problem statement with stat ("average person checks phone 96x/day"), choose apps to lock, set daily goal, grant permissions.
2. Home: big time wallet (minutes left), today's screen time vs goal ring, current streak flame, "Earn time" button.
3. Mission picker: cards for each mission with minutes earned.
4. Mission screens: camera view with live rep counter and skeleton overlay; step counter; breathing animation.
5. Success screen: confetti, "+15 minutes earned", streak update.
6. Stats: daily/weekly screen time chart, minutes earned, missions completed, time saved vs baseline.
7. Settings: locked apps, rewards per mission, schedule (e.g. only lock 9am–11pm), emergency unlock.
8. Paywall.

EMERGENCY UNLOCK
User can unlock without a mission by waiting 60 seconds and typing "I choose to break my streak". This breaks the streak. Max 2 per day.

GAMIFICATION
- Daily streak: kept if user stays under daily screen-time goal.
- Badges: First Mission, 7-day streak, 1,000 squats, 10 hours saved.
- Weekly summary push notification: "You saved 4h 12m this week."

DATA MODEL (Supabase)
users(id, created_at, daily_goal_min, free_allowance_min, timezone)
locked_apps(user_id, platform_app_id, name)
missions_completed(id, user_id, type, reps_or_steps, minutes_earned, created_at)
wallet(user_id, balance_min, updated_at)
usage_daily(user_id, date, screen_minutes, under_goal bool)
streaks(user_id, current, longest)
Store app tokens locally on iOS (tokens are device-only); sync only aggregate stats.

MONETIZATION
Free: 3 locked apps, squats + breathe missions, basic stats.
Premium ($4.99/mo or $29.99/yr, 7-day trial): unlimited apps, all missions, schedules, detailed stats, custom rewards, widgets.

DESIGN
Clean, energetic, dark-mode first. Primary color electric green (#22C55E) on near-black. Rounded cards, bold numbers, smooth micro-animations, haptic feedback on every rep. Font: Inter or SF Pro.

PRIVACY
All camera processing on-device; no video is stored or uploaded. State this clearly in onboarding and the privacy policy.

ACCEPTANCE CRITERIA
- Selected apps are reliably blocked and show the shield on both platforms.
- Squat counter is accurate within ±1 rep over 20 reps in normal lighting.
- Earned minutes unlock apps and re-lock automatically at zero.
- Streak and stats persist across reinstall when logged in.
- Paywall works with RevenueCat sandbox purchases.

Deliver: full project structure, all code, setup steps for entitlements/permissions, and a README. Build step by step, starting with onboarding and app blocking.
```

## 2. HydroLock — Drink Water to Use Your Phone

**Hook:** "Your phone stays thirsty until you drink."

```text
You are a senior mobile engineer and product designer. Build a production-ready MVP of a cross-platform mobile app called "HydroLock" (iOS + Android) using Flutter (or React Native/Expo), Supabase backend, RevenueCat subscriptions.

APP CONCEPT
HydroLock reminds users to drink water at set intervals. If they ignore the reminder, it locks chosen distracting apps until they prove they drank water by taking two photos of their bottle/glass: one before drinking, one after (water level visibly lower). Tagline: "Your phone stays thirsty until you drink."

TARGET USERS
Office workers, students, gym-goers, and anyone who forgets to drink water during the day.

CORE LOOP
1. Onboarding calculates a daily water goal from weight, activity level and climate (show formula result, user can edit).
2. User sets active hours (e.g. 8am–10pm) and interval (default every 90 min).
3. At each interval: gentle notification "Time to drink 250 ml".
4. If not logged within 15 minutes, chosen apps lock (Screen Time API on iOS, AccessibilityService overlay on Android).
5. To unlock: open HydroLock → "Drink check": take BEFORE photo of container → drink → take AFTER photo. On-device image comparison confirms a container is present (ML Kit/Vision image labeling: bottle, glass, cup) and the two photos differ meaningfully. Log the amount.
6. Apps unlock. Progress ring fills toward the daily goal.

VERIFICATION DETAILS
- Photos must be taken live inside the app (no gallery upload).
- Both photos within 3 minutes of each other.
- Container must be detected in both with confidence > 0.6.
- Use a simple image-difference score on the container region; if too similar, ask to retake.
- Optional premium: "smart bottle mode" — user registers their bottle once, the app recognizes it later.

SCREENS
1. Onboarding: goal calculator, active hours, choose apps to lock, permissions.
2. Home: animated water bottle filling up to today's %, ml drunk / goal, next reminder countdown, streak.
3. Drink check camera flow (before → after → success splash animation).
4. Quick-log button for when apps aren't locked (no photo needed, but only counts photo-verified drinks toward "verified streak").
5. History: daily bars for the week, monthly calendar heatmap of goals hit.
6. Settings: container sizes (glass 250 ml, bottle 500 ml, custom), interval, lock on/off, quiet hours, units ml/oz.
7. Paywall.

GAMIFICATION
- Streak: days the goal was hit.
- Plant/pet that grows when you hit your goal and wilts when you miss (cute, shareable).
- Badges: 7-day hydrated, 100 liters lifetime, Early Bird (first glass before 9am).

WIDGETS
Home screen widget showing today's progress ring and a quick "I drank" button.

DATA MODEL
users(id, weight_kg, activity_level, daily_goal_ml, interval_min, active_start, active_end, units)
drinks(id, user_id, amount_ml, verified bool, created_at)
daily(user_id, date, total_ml, goal_hit bool)
streaks(user_id, current, longest)

MONETIZATION
Free: reminders, manual logging, photo verification, lock 1 app.
Premium ($2.99/mo or $19.99/yr): lock unlimited apps, pet companion, smart bottle mode, Apple Health / Google Fit sync, widgets, detailed history.

DESIGN
Fresh and calm: aqua blue (#06B6D4) and white, liquid-wave animations, soft water-drop sounds, bubbly rounded font (Nunito). Light mode first with dark mode support.

HEALTH NOTE
Show a disclaimer that goals are general guidance, and allow users to set a custom goal for medical needs. Cap the calculated goal at a safe maximum.

ACCEPTANCE CRITERIA
- Reminders fire on time in background on both platforms.
- Apps lock after the grace period and unlock after a valid drink check.
- Container detection works for common bottles, glasses and mugs.
- Daily totals reset at local midnight.
- RevenueCat sandbox purchase unlocks premium.

Deliver full code, permission setup, and README. Start with reminders and logging, then add the lock and camera verification.
```

## 3. Verse Gate — Scripture Before Scrolling

**Hook:** "Start your day in the Word, not the feed."

```text
You are a senior mobile engineer and product designer. Build a production-ready MVP of a cross-platform mobile app called "Verse Gate" (iOS + Android) using Flutter (or React Native/Expo), Supabase backend, RevenueCat subscriptions.

APP CONCEPT
Verse Gate keeps social media and entertainment apps locked each morning until the user reads and recites a Bible verse aloud. Speech recognition checks the recitation. Over time, users memorize verses and build a daily devotion streak. Tagline: "Start your day in the Word, not the feed."

TARGET USERS
Christians (teens to adults) who want to put God first in the morning and reduce phone distraction. Also youth groups and churches.

CORE LOOP
1. User chooses apps to lock and a "gate window" (e.g. from wake-up until verse is done, or every day 5am–10am).
2. First time they open a locked app, the shield says "Open the gate with today's verse."
3. In Verse Gate: show today's verse with a short reflection (2–3 sentences). User taps the mic and recites it.
4. On-device speech-to-text compares the transcript to the verse text using fuzzy matching (ignore punctuation/case; pass at ≥ 85% word accuracy). Highlight missed words in red and let them retry.
5. Success: gate opens for the rest of the day, streak +1, verse saved to "My Memorized Verses".

VERSE CONTENT
- Use public-domain translations for the MVP: KJV and World English Bible (WEB). Design the data layer so licensed translations (NIV, ESV, NLT) can be added later via API licensing.
- Curated plans: "30 Verses of Hope", "Peace over Anxiety", "Proverbs for Wisdom", "Psalms in a Month", "Words of Jesus".
- Difficulty levels: Beginner (short verses), Growing (full verses), Deep (2–3 verse passages).
- Spaced repetition: previously memorized verses come back on days 1, 3, 7, 14, 30 as "Review" gates.

ALTERNATE MISSIONS (if user can't speak aloud)
- Type the verse from memory (fill in missing words).
- Arrange word tiles into the correct order.

SCREENS
1. Onboarding: welcome with a verse (Matthew 6:33), choose translation, choose plan, pick apps to lock, set gate window, permissions.
2. Home: today's verse card, devotion streak, "Recite now" button, plan progress.
3. Recite screen: verse text (can be hidden for memory mode), mic button with waveform, live transcript, result with word highlighting.
4. Success: peaceful animation (sunrise / gate opening), share card with verse image for Instagram stories / WhatsApp status.
5. My Verses library: memorized verses, search, review mode, flashcards.
6. Plans: browse and start plans.
7. Prayer journal (simple): one prayer note per day.
8. Settings, paywall.

COMMUNITY (v1.1, design data model now)
Groups: a church or youth group shares a plan; leaderboard of streaks; leader can push the verse of the week.

DATA MODEL
users(id, translation, plan_id, gate_start, gate_end, timezone)
verses(id, reference, translation, text, plan_id, order)
recitations(id, user_id, verse_id, accuracy, mode, created_at)
memorized(user_id, verse_id, next_review_date, interval_days)
streaks(user_id, current, longest)
groups(id, name, plan_id, owner_id), group_members(group_id, user_id)

MONETIZATION
Free: one plan, KJV/WEB, recite mode, lock 2 apps.
Premium ($3.99/mo or $24.99/yr): all plans, review system, unlimited app locks, verse share cards, prayer journal, groups. Offer a church/group plan later.

DESIGN
Warm, reverent, calm. Cream background (#FBF7F0), deep navy (#1E293B) text, soft gold accents (#D4A84B). Serif font for verses (Lora / Playfair), clean sans for UI. Gentle sunrise gradients. No loud gamification; streak shown as a growing olive branch or lamp.

PRIVACY
Speech recognition on-device; audio never stored or uploaded.

ACCEPTANCE CRITERIA
- Locked apps open only after a successful recitation inside the gate window.
- Speech matching tolerates small mistakes and different accents; shows missed words.
- Spaced repetition schedules reviews correctly.
- Share card generates a clean image with verse and reference.
- Works offline after first content download.

Deliver full code, verse seed data for the 5 plans (KJV + WEB), permission setup, and README.
```

## 4. Sunlight — Get Outside to Start Your Day

**Hook:** "10 minutes of sun before 10 minutes of scrolling."

```text
You are a senior mobile engineer and product designer. Build a production-ready MVP of a cross-platform mobile app called "Sunlight" (iOS + Android) using Flutter (or React Native/Expo), Supabase backend, RevenueCat subscriptions.

APP CONCEPT
Sunlight keeps distracting apps locked each morning until the user gets outside and gets morning daylight. Verification: a live photo of the sky (on-device classifier confirms outdoor sky), plus an optional timer of outdoor minutes. Based on circadian-rhythm research showing morning light improves energy, mood and sleep. Tagline: "10 minutes of sun before 10 minutes of scrolling."

TARGET USERS
Remote workers, students, people with low morning energy or poor sleep, wellness and biohacking fans.

CORE LOOP
1. User sets wake time and morning lock window (e.g. wake until 11am) and target outdoor minutes (default 10).
2. Morning: locked apps show "Go get some sun first."
3. In Sunlight: tap "I'm outside" → take a live sky photo. On-device image classifier (ML Kit / Vision labels: sky, cloud, outdoor, sunlight) must pass. Also read ambient light where available (Android light sensor) as an extra signal; reject very dark indoor scenes.
4. Start the outdoor timer. Using GPS movement or just keeping the app open, count minutes. Show sunrise/sunset times and today's UV index and weather.
5. When the timer completes: apps unlock, streak +1, the photo is added to a "Sky Journal" (a beautiful grid of every morning's sky).

WEATHER HANDLING
On cloudy/rainy days, still require going outside but recommend longer exposure (e.g. 20 min). Use a free weather API (Open-Meteo) for UV index, cloud cover and sunrise time. Night-shift mode: user sets a custom "morning".

SCREENS
1. Onboarding: why morning light matters (3 short science-backed cards with sources), wake time, lock window, apps to lock, permissions (camera, location, notifications).
2. Home: sunrise time, today's status (locked/unlocked), streak sun icon, weather and UV, "Go outside" button.
3. Sky check camera with framing guide ("point up at the sky").
4. Outdoor timer: big circular timer, gentle ambient sound option, suggestions ("walk around the block", "drink your coffee outside").
5. Sky Journal: photo grid by date, monthly collage, shareable "30 skies" video/collage.
6. Insights: average time outside, streak, self-rated energy (1–5 quick check-in each morning) charted against outdoor minutes.
7. Settings, paywall.

GAMIFICATION
- Streak of sunlit mornings.
- Badges: Sunrise Chaser (outside before sunrise), Rain or Shine (went out on a rainy day), 30 Skies.
- Monthly sky collage share card.

DATA MODEL
users(id, wake_time, lock_until, target_min, lat_lon_rounded, timezone)
sessions(id, user_id, date, photo_local_path, outdoor_min, weather, uv, energy_rating, verified bool)
streaks(user_id, current, longest)
Store photos locally by default; optional encrypted cloud backup for premium.

MONETIZATION
Free: sky check, timer, lock 2 apps, basic streak.
Premium ($3.99/mo or $24.99/yr): unlimited app locks, Sky Journal collages, energy insights, cloud backup, custom schedules, widgets.

DESIGN
Warm sunrise palette: soft orange (#FB923C) to golden yellow (#FACC15) gradients, with a deep blue night state before unlock. Large, airy layout, rounded typography (Poppins). The home background shifts color with the real time of day.

ACCEPTANCE CRITERIA
- Classifier accepts real sky photos and rejects indoor ceilings and screens in most cases.
- Photos must be taken live in-app, never from the gallery.
- Timer continues if screen locks; apps unlock only when target reached.
- Weather and sunrise data load for the user's location.
- Sky Journal shows all past photos by date.

Deliver full code, permission setup, and README.
```

## 5. StudyLock — No Games Until Homework's Done

**Hook:** "Study first, play guilt-free."

```text
You are a senior mobile engineer and product designer. Build a production-ready MVP of a cross-platform mobile app called "StudyLock" (iOS + Android) using Flutter (or React Native/Expo), Supabase backend, RevenueCat subscriptions, and an LLM API (Claude or similar) for quiz generation.

APP CONCEPT
StudyLock locks games, YouTube and social apps until the student completes a focused study session AND passes a short quiz on what they studied. The student photographs their notes or textbook page; AI generates 3 questions from it. Pass the quiz → apps unlock for a reward period. Tagline: "Study first, play guilt-free."

TARGET USERS
High school and university students, exam preparers (board exams, entrance exams, certifications), and parents who want their kids to study before gaming.

CORE LOOP
1. Student sets daily study goal (e.g. 2 sessions of 25 min) and chooses apps to lock.
2. Start a session: choose subject, timer (Pomodoro 25/5 default). During the session ALL distracting apps are hard-locked.
3. End of session: photograph the notes/page studied (OCR on-device with ML Kit Text Recognition / Vision).
4. Send extracted text to the LLM backend function → returns 3 multiple-choice questions with answers and short explanations (JSON).
5. Student answers. Pass = 2 of 3 correct. Fail = review explanations and retry with new questions.
6. Pass → apps unlock for reward time (e.g. 20 min per session). Streak and XP update.

LLM PROMPT (server-side, Supabase Edge Function)
"From the following study notes, write 3 multiple-choice questions testing understanding (not trivia). Each with 4 options, one correct, and a 1-sentence explanation. Return JSON: [{question, options[4], correct_index, explanation}]. Notes: {text}"
Rate-limit per user; cache by text hash; never store the photo on the server.

PARENT MODE (premium family plan)
- Parent links to child's device with a code.
- Parent sets required study minutes, sees session history and quiz scores, can approve bonus play time remotely.
- On iOS use FamilyControls with .child authorization when in parent mode.

SCREENS
1. Onboarding: student or parent, exam/subject setup, daily goal, apps to lock, permissions.
2. Home: today's study progress, reward minutes available, streak, "Start session".
3. Focus timer: big countdown, subject label, ambient sound options (rain, lo-fi, café), locked indicator.
4. Note capture: camera with page-edge detection, OCR preview (editable).
5. Quiz: one question at a time, instant feedback, explanation.
6. Result: pass/fail, minutes earned, XP gained.
7. Stats: study hours by subject, weekly chart, quiz accuracy.
8. Flashcard review: every generated question saved into a deck for spaced review.
9. Parent dashboard (if parent), settings, paywall.

GAMIFICATION
XP and levels, study streak, subject mastery bars, optional friend leaderboard for weekly study hours.

DATA MODEL
users(id, role student|parent, linked_child_id, daily_goal_sessions)
sessions(id, user_id, subject, minutes, started_at, completed bool)
quizzes(id, session_id, questions_json, score, passed bool)
flashcards(id, user_id, question_json, next_review)
rewards(user_id, balance_min)
streaks(user_id, current, longest)

MONETIZATION
Free: 2 sessions/day with quiz, lock 3 apps.
Premium ($4.99/mo or $34.99/yr): unlimited sessions and quizzes, flashcards, stats, sounds.
Family ($7.99/mo): parent mode for up to 3 children.

DESIGN
Focused and modern: deep indigo (#4F46E5) primary, mint green success, white cards, minimal distraction during focus mode (dark, just the timer). Font: Inter. Friendly study mascot (an owl) for streak and empty states.

ACCEPTANCE CRITERIA
- Apps are fully blocked during sessions and unlock only after a passed quiz.
- OCR handles printed text and clear handwriting.
- LLM returns valid JSON; app handles errors with a fallback (retry, or self-review mode).
- Parent mode shows the child's history in near real time.
- No note photos stored server-side.

Deliver full code including the edge function, permission setup, and README.
```

## 6. Bedtime Bouncer — Actually Go to Sleep

**Hook:** "Your phone kicks you out of the club at 11."

```text
You are a senior mobile engineer and product designer. Build a production-ready MVP of a cross-platform mobile app called "Bedtime Bouncer" (iOS + Android) using Flutter (or React Native/Expo), Supabase backend, RevenueCat subscriptions.

APP CONCEPT
Bedtime Bouncer is a friendly-but-firm "bouncer" that closes your phone at bedtime. 30 minutes before bedtime it starts a wind-down: the user must complete a short wind-down mission (journal 3 sentences, 5 stretches, or a breathing exercise). At bedtime, distracting apps lock until wake time. Getting in after hours requires a tough "bribe" mission. Tagline: "Your phone kicks you out of the club at 11."

TARGET USERS
People who stay up late scrolling ("revenge bedtime procrastination"), students, young professionals, anyone wanting better sleep.

CORE LOOP
1. User sets bedtime, wake time, apps to lock, and a sleep goal (hours).
2. T-30 min: notification from the Bouncer character ("Last call! 30 minutes left."). Screen suggests dimming and enabling Do Not Disturb.
3. Wind-down mission (choose one): journal 3 sentences about the day, 5 guided stretches (camera optional), 4-7-8 breathing for 2 min, or listen to a 5-min sleep story.
4. Bedtime: apps lock (Screen Time API / AccessibilityService overlay). Only phone, messages, alarm, music/sleep sounds allowed.
5. After hours: to open a locked app, complete a "bribe": 30 squats with camera OR solve 5 math problems OR wait 5 minutes. Each bribe gives only 10 minutes and is logged as a "late night".
6. Morning: user rates sleep quality (1–5) and the app shows their "Bouncer Report".

SLEEP INSIGHTS
- Time the phone was put down (last unlock) vs bedtime.
- Sleep duration estimate (last unlock to first unlock), optionally from Apple Health / Health Connect sleep data.
- Weekly chart of bedtime consistency and sleep rating.

SCREENS
1. Onboarding: the Bouncer character introduces itself, sleep goal, bedtime/wake time, apps to lock, permissions.
2. Home: countdown to bedtime, last night's report card, streak (nights on time).
3. Wind-down mission screens (journal input, stretch animations, breathing circle, story player).
4. Locked overlay with the Bouncer character and "Bribe the bouncer" button.
5. Bribe missions.
6. Morning report: on-time or late, hours slept, rating, streak.
7. Insights charts.
8. Settings (different bedtime per weekday, weekend mode), paywall.

CHARACTER & TONE
The Bouncer is a big, kind, funny character (illustrated, not scary) with rotating witty lines: "Nice try. The feed will still be there tomorrow." Tone is playful, never shaming.

GAMIFICATION
On-time streak, badges (7 nights on time, Zero Bribes week), monthly "Bouncer Report" share card.

DATA MODEL
users(id, bedtime, wake_time, sleep_goal_h, weekday_schedule_json)
nights(id, user_id, date, winddown_done bool, winddown_type, last_unlock_at, first_unlock_at, bribes_count, rating)
journal_entries(id, user_id, date, text)
streaks(user_id, current, longest)

MONETIZATION
Free: one schedule, breathing wind-down, lock 3 apps, basic report.
Premium ($3.99/mo or $27.99/yr): all wind-down missions, sleep stories, per-day schedules, insights, health sync, unlimited apps.

DESIGN
Night-time palette: deep navy/purple (#1E1B4B), soft lavender (#A78BFA), warm amber for warnings. Low brightness UI after sunset, no bright whites. Rounded, cozy font (Quicksand). Smooth, slow animations.

ACCEPTANCE CRITERIA
- Apps lock exactly at bedtime and unlock at wake time.
- Essential apps (phone, messages, alarm, chosen music app) stay usable.
- Bribe missions unlock for 10 min and are counted.
- Morning report appears on first unlock after wake time.
- Schedules handle crossing midnight and time zones correctly.

Deliver full code, permission setup, and README.
```

## 7. Pay-to-Quit — Bet on Yourself

**Hook:** "Put your money where your motivation is."

This one handles real money, so check the payment rules in your country and the app stores before launch. The prompt avoids gambling by sending lost stakes to charity, never to you or other users.

```text
You are a senior mobile engineer and product designer. Build a production-ready MVP of a cross-platform mobile app called "Pay-to-Quit" (iOS + Android) using Flutter (or React Native/Expo), Supabase backend, and Stripe for stakes.

APP CONCEPT
Users create a commitment (e.g. "Gym 4x per week for 4 weeks") and stake money ($5–$100). The app verifies progress automatically. If they succeed, they get the full stake back. If they fail, the stake is donated to a charity they chose at the start (optionally an "anti-charity" — a cause they dislike, for extra motivation). Tagline: "Put your money where your motivation is."

TARGET USERS
Adults 20–45 who repeatedly start and abandon goals: gym, running, waking up early, quitting a habit, studying.

GOAL TYPES & VERIFICATION (MVP)
- Gym visits: user saves the gym location once; a check-in counts if GPS shows them inside the geofence for ≥ 30 minutes.
- Steps: daily step goal via HealthKit / Health Connect.
- Running/workouts: workout minutes from Apple Health / Health Connect / Strava API.
- Wake-up: check in with a selfie in the app before a set time (front camera, live, face detected on-device).
- Custom with referee: user names a friend ("referee") who confirms or denies each check-in via a link/app notification.

STAKE FLOW
1. Create goal: type, frequency, duration (1–8 weeks), stake amount, charity selection.
2. Payment: authorize/charge via Stripe; hold the funds as a pending stake (clearly show the terms).
3. Weekly evaluation: each week is pass/fail. Stake split per week (e.g. $40 over 4 weeks = $10/week). Failed weeks' money goes to the charity; passed weeks are refunded at the end.
4. Grace: one "life happens" pass per goal (sick day) that requires a short note.
5. End: summary screen, refund issued, donation receipt shown.

IMPORTANT: The company never keeps lost stakes and users never win other users' money (to avoid gambling classification). Monetize through a small platform fee and premium subscription only. Include clear terms, refund policy, and dispute flow.

SCREENS
1. Onboarding: how it works in 3 steps, examples, trust ("100% of lost money goes to charity").
2. Create commitment wizard: goal → frequency → duration → stake slider → charity → referee (optional) → pay.
3. Home: active commitments with progress ("2/4 gym visits this week, 3 days left"), money at stake.
4. Check-in screens: auto GPS status, selfie check-in, referee status.
5. Week result: pass (green, money safe) or fail (red, $X donated to charity).
6. History: completed commitments, money saved, money donated, success rate.
7. Charity picker: 10–20 vetted charities via a donation API (e.g. Every.org or GlobalGiving).
8. Settings, payment methods, terms.

NOTIFICATIONS
Smart reminders: "You need 2 more gym visits by Sunday or $10 goes to charity." Referee notifications.

DATA MODEL
users(id, stripe_customer_id)
commitments(id, user_id, type, target_per_week, weeks, stake_cents, charity_id, anti_charity bool, referee_contact, status)
checkins(id, commitment_id, type, verified bool, evidence_json, created_at)
weeks(id, commitment_id, week_no, passed bool, evaluated_at)
payouts(id, commitment_id, type refund|donation, amount_cents, status)

MONETIZATION
5% platform fee on stakes (shown upfront) + Premium ($4.99/mo): unlimited simultaneous goals, Strava integration, anti-charity option, advanced stats.

DESIGN
Bold and serious-but-motivating: black and white base, money green (#16A34A) for safe, alert red (#DC2626) for at-risk. Big numbers, strong typography (Space Grotesk). Trust signals everywhere.

ACCEPTANCE CRITERIA
- Stripe payment, hold and refund flows work in test mode end to end.
- Geofence check-ins verify reliably and resist simple spoofing (detect mock-location apps on Android).
- Weekly evaluation runs as a scheduled backend job in the user's timezone.
- Donation records are logged and shown to users.
- Terms and dispute flow are accessible before payment.

Deliver full code including backend jobs, Stripe webhooks, and README.
```

## 8. Gratitude Lock — Three Good Things to Unlock

**Hook:** "Begin every day noticing what's good."

```text
You are a senior mobile engineer and product designer. Build a production-ready MVP of a cross-platform mobile app called "Gratitude Lock" (iOS + Android) using Flutter (or React Native/Expo), Supabase backend, RevenueCat subscriptions.

APP CONCEPT
The first time each day the user opens a chosen distracting app, it's locked until they write 3 things they're grateful for. Over months, these entries become a beautiful, searchable gratitude journal they can scroll back through. Tagline: "Begin every day noticing what's good."

TARGET USERS
Adults and teens interested in mental wellbeing, journaling, mindfulness, and starting the day positively.

CORE LOOP
1. User picks apps to lock until the daily entry is done (or a set morning window).
2. On opening a locked app: shield says "3 good things first."
3. In Gratitude Lock: three input fields, each minimum 3 words (prevents "a", "b", "c"). Optional: add a photo, mood emoji, and voice note (voice transcribed on-device).
4. Rotating gentle prompts if stuck: "Someone who helped you recently", "A small thing you enjoyed yesterday", "Something about your body you're thankful for".
5. Save → apps unlock for the day, streak +1, entry added to the journal.

ANTI-CHEAT (soft)
Minimum word count, block duplicate entries from previous days, and gently suggest variety if the same words repeat often. Keep it kind, never punishing.

JOURNAL FEATURES
- Timeline of all entries with photos.
- "On this day" memories (1 month / 1 year ago).
- Search by word or person.
- Word cloud of most frequent gratitude themes.
- Random "happy memory" card on tough days (a button: "Show me something good").
- Mood trend chart over time.

SCREENS
1. Onboarding: short explanation of gratitude research benefits, apps to lock, preferred time, reminder, permissions.
2. Home: today's entry status, streak, "On this day" card, write button.
3. Entry screen: 3 fields with soft animations, prompt chips, photo/mood/voice options.
4. Success: calm animation (flower blooming), affirmation line.
5. Journal timeline and search.
6. Insights: mood trend, word cloud, streak calendar.
7. Settings: lock apps, reminder time, Face ID / PIN lock for journal privacy, export to PDF.
8. Paywall.

PRIVACY
Journal is private: optional end-to-end encryption for cloud sync, biometric lock, export and delete-all options. No analytics on entry text.

GAMIFICATION (gentle)
Streak shown as a garden: each day adds a flower; missing a day doesn't destroy the garden, it just pauses growth. Milestones at 7, 30, 100, 365 days.

DATA MODEL
users(id, lock_window, reminder_time, encryption_enabled)
entries(id, user_id, date, item1, item2, item3, mood, photo_path, voice_transcript, created_at)
streaks(user_id, current, longest)

MONETIZATION
Free: daily lock + entries, last 30 days of journal, 1 locked app.
Premium ($2.99/mo or $19.99/yr): unlimited history, photos and voice, On this day, insights, PDF export, unlimited apps, themes.

DESIGN
Soft and uplifting: blush pink (#F9A8D4), sage green (#86EFAC), cream background. Handwritten-style accent font (Caveat) with clean body font (Nunito). Paper-texture journal pages. Light, calm motion.

ACCEPTANCE CRITERIA
- Locked apps open only after a valid 3-item entry each day.
- Journal loads fast with hundreds of entries; search works offline.
- Biometric lock protects the journal.
- PDF export produces a nicely formatted document.
- Entries never leave the device unencrypted when E2E is on.

Deliver full code, permission setup, and README.
```

## 9. Buddy Alarm — Wake Up Together

**Hook:** "Don't let your friend down." Grows by itself, because every user invites a friend.

```text
You are a senior mobile engineer and product designer. Build a production-ready MVP of a cross-platform mobile app called "Buddy Alarm" (iOS + Android) using Flutter (or React Native/Expo), Supabase backend (auth, realtime, push), RevenueCat subscriptions.

APP CONCEPT
Buddy Alarm is a social alarm clock. Two or more friends share an alarm. When it rings, each person turns it off by taking a live "I'm up" selfie (face detected, eyes open). The group's streak only grows if EVERYONE wakes up within 10 minutes. Snooze is visible to your buddies. Tagline: "Don't let your friend down."

TARGET USERS
Friends, couples, roommates, study partners, gym buddies, and online accountability groups who want to wake up early together.

CORE LOOP
1. Create a "wake squad" (2–6 people), invite via link/WhatsApp/SMS/code.
2. Set a shared alarm time (each member's local time zone handled; option for "same moment worldwide" or "same local time").
3. Alarm rings (iOS AlarmKit on iOS 26+, critical notification fallback; Android exact AlarmManager + full-screen intent). Loud, escalating sound.
4. To dismiss: take a live selfie. On-device face detection must find a face with eyes open (ML Kit / Vision). Optional extra mission: 10 jumping jacks or a math problem.
5. Selfie is posted to the squad's "Morning Wall" with the wake-up time.
6. If a member hasn't checked in after 5 min, others can "nudge" them (sends a loud push + optional call shortcut).
7. All up within 10 min → squad streak +1 with a celebration. Anyone late → streak resets and a playful "who slept in" card shows.

SNOOZE
Allowed once for 5 minutes, but the squad sees "Alex snoozed" in real time.

SCREENS
1. Onboarding: create or join squad, set name and photo, permissions (notifications, alarms, camera).
2. Home: next alarm countdown, squad streak flame, members' avatars with last night status.
3. Alarm ringing screen: big time, "I'm up" button opens camera.
4. Selfie check-in camera with face guide.
5. Morning Wall: today's selfies in a grid with times, reactions (emoji), comments.
6. Squad settings: alarm time, days of week, mission type, sound.
7. Stats: personal wake-up times vs alarm, on-time rate, squad leaderboard (who's up first most often).
8. Paywall.

SHARING & GROWTH
- Invite link with deep linking; invited friend lands straight in the squad after install.
- Weekly squad recap card to share on Instagram/WhatsApp ("Our squad woke up at 5:30am 6/7 days").
- Public squads (v1.1): join a themed group like "5am Club" or "Exam prep wake-up".

DATA MODEL
users(id, name, avatar_url, timezone, push_token)
squads(id, name, alarm_time, mode same_local|same_moment, days_mask, mission_type, created_by)
squad_members(squad_id, user_id, joined_at)
checkins(id, squad_id, user_id, date, selfie_url, woke_at, snoozed bool)
squad_streaks(squad_id, current, longest)
reactions(checkin_id, user_id, emoji)
Selfies auto-delete after 7 days unless saved.

MONETIZATION
Free: one squad up to 3 members, selfie mission.
Premium ($3.99/mo or $24.99/yr): unlimited squads, up to 6 members, extra missions, custom sounds, stats, saved selfie history. Only one member needs premium for squad features (encourages purchase).

DESIGN
Fun and social: bright coral (#F97316) and sunny yellow on white, playful rounded font (Baloo or Nunito), big avatars, emoji reactions, confetti for squad streaks.

ACCEPTANCE CRITERIA
- Alarm rings reliably even when the app is closed or the phone is locked/silent (as far as platform allows).
- Alarm cannot be dismissed without a valid live selfie (except emergency off with a 30-second hold, counted as a miss).
- Realtime updates show squad check-ins within seconds.
- Time zones handled correctly for both modes.
- Invite deep links work on fresh installs.

Deliver full code, permission setup, and README.
```

## 10. Spend Shield — Think Before You Buy

**Hook:** "Your wallet's bouncer."

```text
You are a senior mobile engineer and product designer. Build a production-ready MVP of a cross-platform mobile app called "Spend Shield" (iOS + Android) using Flutter (or React Native/Expo), Supabase backend, RevenueCat subscriptions.

APP CONCEPT
Spend Shield puts a mindful pause in front of shopping and food-delivery apps (Amazon, Daraz, Shein, Temu, Uber Eats, Foodpanda, etc. — user chooses). When the user opens one, it's shielded: they must wait 60 seconds, answer 3 quick reflection questions, and see their savings goal before the app opens. Money they decide NOT to spend is logged as "saved". Tagline: "Your wallet's bouncer."

TARGET USERS
Young adults (18–35) who impulse-buy online, order too much food delivery, or are saving for a goal (trip, phone, emergency fund).

CORE LOOP
1. Onboarding: choose apps to shield, set a savings goal (name, image, target amount, currency), optional monthly shopping budget.
2. User opens a shielded app → shield screen: "Pause. Let's think for 60 seconds."
3. During the countdown, answer:
   - What do you want to buy? (text)
   - How much is it? (amount)
   - Do you need it, or want it? Will you still want it in 7 days? (choice)
4. Screen shows: price as % of savings goal, price in hours of work (user's hourly rate, optional), and their goal image.
5. User chooses:
   a) "Skip it" → amount added to "Saved" counter, goal progress bar moves, celebration.
   b) "Add to 7-day wishlist" → app reminds them in 7 days to decide again.
   c) "I still want it" → app opens for 15 minutes; purchase is logged to budget.

WISHLIST
Items wait 7 days. After 7 days: "Do you still want the wireless earbuds ($45)?" Most people say no → saved amount counted. Stats show % of wishlist items abandoned.

SCREENS
1. Onboarding: impulse-spending facts, choose apps, set goal with photo, budget, currency (support NPR, INR, USD, EUR and more), permissions.
2. Home: total saved this month (big number), goal progress with image, budget left, streak of no-impulse days.
3. Shield/pause screen with countdown and reflection questions.
4. Decision screen with goal impact visuals.
5. Wishlist with countdowns.
6. Insights: saved vs spent by month, top tempting apps, time of day you're most tempted (e.g. late night), categories.
7. Goals: multiple goals, completed goals celebration.
8. Settings, paywall.

SMART TOUCHES
- Late-night mode: stricter pause (120 seconds) between 10pm and 4am when impulse buying peaks.
- Payday mode: extra reminders around the user's payday.
- Friendly reflection lines: "Future you says thanks."

PRIVACY
No bank connection required for MVP (manual amounts only). All spending data stays private; no selling data.

DATA MODEL
users(id, currency, hourly_rate, monthly_budget, payday)
goals(id, user_id, name, image_path, target_amount, saved_amount, completed bool)
pauses(id, user_id, app_id, item, amount, decision skip|wishlist|buy, created_at)
wishlist(id, user_id, item, amount, decide_at, final_decision)
streaks(user_id, current, longest)

MONETIZATION
Free: shield 2 apps, one goal, basic counter.
Premium ($2.99/mo or $19.99/yr): unlimited apps and goals, wishlist reminders, insights, late-night mode, widgets, export.

DESIGN
Calm and trustworthy: deep teal (#0F766E) and gold (#EAB308) for savings, white background, large money numbers with satisfying count-up animation and coin sound when saving. Font: Manrope.

ACCEPTANCE CRITERIA
- Shielded apps always show the pause screen first; the countdown cannot be skipped.
- "Skip it" updates saved total and goal progress instantly.
- Wishlist notifications fire after 7 days.
- Multi-currency formatting is correct.
- Late-night mode activates by local time.

Deliver full code, permission setup, and README.
```
