import os

BASE = r"D:\claude_project\habit apps\01_unlock"
WEB_DIR = os.path.join(BASE, "web")

def write_file(rel_path, content):
    full_path = os.path.join(BASE, rel_path)
    os.makedirs(os.path.dirname(full_path), exist_ok=True)
    with open(full_path, "w", encoding="utf-8") as f:
        f.write(content.strip() + "\n")
    print(f"Generated: {rel_path}")

# ==========================================
# 1. WEB: index.html
# ==========================================
index_html = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Unlock — Scroll After You've Earned It | Habit-Lock App</title>
    <meta name="description" content="Unlock locks your distracting social apps until you complete healthy movement or focus missions. 20 squats for 15 minutes of scrolling. Turn doomscrolling into daily strength.">
    
    <!-- OpenGraph & Twitter -->
    <meta property="og:title" content="Unlock — Scroll After You've Earned It">
    <meta property="og:description" content="Break your doomscrolling habit. Earn your screen time with on-device verified squats, steps, reading, and breathing.">
    <meta property="og:type" content="website">
    <meta property="og:image" content="https://unlockapp.com/assets/og-cover.jpg">
    <meta name="twitter:card" content="summary_large_image">

    <!-- Fonts -->
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=Plus+Jakarta+Sans:wght@700;800&display=swap" rel="stylesheet">
    <link rel="stylesheet" href="styles.css">
</head>
<body class="dark-theme">

    <!-- Frosted Navigation -->
    <header class="site-header">
        <div class="header-inner">
            <a href="index.html" class="brand-lockup">
                <div class="brand-icon">⚡</div>
                <span class="brand-name">Unlock</span>
            </a>

            <nav class="nav-links">
                <a href="#how-it-works" class="nav-link">How It Works</a>
                <a href="#missions" class="nav-link">Missions</a>
                <a href="#calculator" class="nav-link">Savings Calculator</a>
                <a href="#privacy" class="nav-link">Privacy</a>
                <a href="#pricing" class="nav-link">Pricing</a>
            </nav>

            <div class="header-actions">
                <a href="#download" class="btn-primary-sm">Get App</a>
            </div>
        </div>
    </header>

    <!-- Hero Section -->
    <section class="hero-section">
        <div class="container hero-grid">
            <div class="hero-content">
                <div class="hero-pill">🔥 10 HABIT-LOCK SUITE — APP #01</div>
                <h1 class="hero-title">Scroll after you've <span class="gradient-text">earned it.</span></h1>
                <p class="hero-subtitle">
                    The average person checks their phone 96 times a day and loses 3.5 hours to doomscrolling. Unlock puts an unyielding lock on Instagram, TikTok, and YouTube—and only opens when you complete a verified healthy movement mission.
                </p>

                <div class="hero-ctas">
                    <a href="#download" class="btn-primary">Download for Android →</a>
                    <a href="#simulator" class="btn-secondary">Try Interactive Mockup</a>
                </div>

                <div class="hero-metrics">
                    <div class="metric-item">
                        <span class="metric-val">100%</span>
                        <span class="metric-lbl">On-Device AI</span>
                    </div>
                    <div class="metric-divider"></div>
                    <div class="metric-item">
                        <span class="metric-val">4.2 hrs</span>
                        <span class="metric-lbl">Saved / Week Avg</span>
                    </div>
                    <div class="metric-divider"></div>
                    <div class="metric-item">
                        <span class="metric-val">0 video</span>
                        <span class="metric-lbl">Recorded or Sent</span>
                    </div>
                </div>
            </div>

            <!-- Interactive iPhone Mockup -->
            <div class="hero-mockup" id="simulator">
                <div class="iphone-frame">
                    <div class="iphone-notch"></div>
                    <div class="iphone-screen">
                        <div class="app-header">
                            <span class="app-time">9:41</span>
                            <span class="app-icons">📶 🔋</span>
                        </div>

                        <!-- App Internal UI -->
                        <div class="phone-app-body">
                            <div class="phone-top-bar">
                                <span class="phone-logo">Unlock ⚡</span>
                                <span class="phone-streak" id="phoneStreakDisplay">4d 🔥</span>
                            </div>

                            <div class="phone-wallet-card">
                                <span class="phone-card-lbl">TIME WALLET BALANCE</span>
                                <div class="phone-wallet-number">
                                    <span id="phoneWalletMinutes">15</span>
                                    <span class="phone-min-unit">MIN</span>
                                </div>
                                <div class="phone-progress-bg">
                                    <div class="phone-progress-fill" id="phoneProgressFill" style="width: 25%;"></div>
                                </div>
                                <span class="phone-target-text">Daily Limit: 60 min</span>
                            </div>

                            <!-- Live Mission Simulator Buttons -->
                            <div class="phone-missions-label">TAP TO COMPLETE MISSION:</div>
                            <div class="phone-mission-buttons">
                                <button class="phone-btn-mission" onclick="simulateMission('squats', 15)">
                                    <span>🏋️ 20 Squats</span>
                                    <span class="badge-earn">+15m</span>
                                </button>
                                <button class="phone-btn-mission" onclick="simulateMission('steps', 10)">
                                    <span>🚶 500 Steps</span>
                                    <span class="badge-earn">+10m</span>
                                </button>
                                <button class="phone-btn-mission" onclick="simulateMission('breathe', 5)">
                                    <span>🧘 2-Min Breathe</span>
                                    <span class="badge-earn">+5m</span>
                                </button>
                                <button class="phone-btn-mission" onclick="simulateMission('read', 10)">
                                    <span>📖 5-Min Reading</span>
                                    <span class="badge-earn">+10m</span>
                                </button>
                            </div>

                            <div class="phone-live-notice" id="phoneNotice">
                                Tap any mission above to test the time wallet!
                            </div>
                        </div>
                    </div>
                </div>
            </div>
        </div>
    </section>

    <!-- How It Works Section -->
    <section class="section" id="how-it-works">
        <div class="container">
            <div class="section-header">
                <span class="section-tag">THE UNBREAKABLE LOOP</span>
                <h2 class="section-title">How Unlock re-engineers your dopamine</h2>
                <p class="section-sub">Instead of relying on fragile willpower, Unlock introduces deliberate, physical friction.</p>
            </div>

            <div class="steps-grid">
                <div class="step-card">
                    <div class="step-num">01</div>
                    <h3 class="step-title">Choose Distracting Apps</h3>
                    <p class="step-desc">Pick your greatest time-sinks: Instagram, TikTok, YouTube, X, Reddit, or mobile games. Set your free daily allowance.</p>
                </div>

                <div class="step-card">
                    <div class="step-num">02</div>
                    <h3 class="step-title">The Unforgiving Shield</h3>
                    <p class="step-desc">Whenever you instinctively tap a locked app, Unlock intercepts it with a full-screen shield. Your wallet is empty: you cannot enter.</p>
                </div>

                <div class="step-card">
                    <div class="step-num">03</div>
                    <h3 class="step-title">Complete Verified Mission</h3>
                    <p class="step-desc">Do 20 squats in front of your front camera. ML Kit counts full hip-knee depth in real time. Or walk 500 steps. No cheating allowed.</p>
                </div>

                <div class="step-card">
                    <div class="step-num">04</div>
                    <h3 class="step-title">Scroll 100% Guilt-Free</h3>
                    <p class="step-desc">15 minutes are credited to your Time Wallet. Apps unlock. When the timer hits 0, they immediately lock again. You stay in control.</p>
                </div>
            </div>
        </div>
    </section>

    <!-- Missions Deep Dive -->
    <section class="section bg-surface" id="missions">
        <div class="container">
            <div class="section-header">
                <span class="section-tag">VERIFIED ON-DEVICE MISSIONS</span>
                <h2 class="section-title">5 Ways to Earn Your Screen Time</h2>
                <p class="section-sub">All verification is computed locally on your device with Google ML Kit & hardware sensors. Zero video recorded.</p>
            </div>

            <div class="missions-grid">
                <div class="mission-card">
                    <div class="mission-icon">🏋️</div>
                    <div class="mission-header">
                        <h3>20 Squats</h3>
                        <span class="mission-badge">+15 Min Wallet</span>
                    </div>
                    <p>Computer Vision analyzes skeletal posture. Counts a rep only when hip drops below knee level and returns to standing.</p>
                    <div class="mission-meta">Camera Pose AI · 60 seconds</div>
                </div>

                <div class="mission-card">
                    <div class="mission-icon">💪</div>
                    <div class="mission-header">
                        <h3>10 Push-ups</h3>
                        <span class="mission-badge">+15 Min Wallet</span>
                    </div>
                    <p>Tracks elbow flexion angle to 90 degrees and requires straight plank alignment. Perfect for a quick upper-body burst.</p>
                    <div class="mission-meta">Camera Pose AI · 45 seconds</div>
                </div>

                <div class="mission-card">
                    <div class="mission-icon">🚶</div>
                    <div class="mission-header">
                        <h3>500 Steps</h3>
                        <span class="mission-badge">+10 Min Wallet</span>
                    </div>
                    <p>Pedometer step-counter requires you to get up from your desk and take a brisk 4-minute walk around your home or office.</p>
                    <div class="mission-meta">Hardware Sensor · ~4 minutes</div>
                </div>

                <div class="mission-card">
                    <div class="mission-icon">📖</div>
                    <div class="mission-header">
                        <h3>5-Min Focused Reading</h3>
                        <span class="mission-badge">+10 Min Wallet</span>
                    </div>
                    <p>Built-in high-signal reader with curated essays on neuroscience, focus, and psychology. Accelerometer checks stillness.</p>
                    <div class="mission-meta">Curated Micro-Essays · 5 minutes</div>
                </div>

                <div class="mission-card">
                    <div class="mission-icon">🧘</div>
                    <div class="mission-header">
                        <h3>Guided Breathing</h3>
                        <span class="mission-badge">+5 Min Wallet</span>
                    </div>
                    <p>2-minute 4-7-8 parasympathetic breath circle with haptic feedback to calm your nervous system and erase the scroll itch.</p>
                    <div class="mission-meta">Haptic Pacer · 2 minutes</div>
                </div>
            </div>
        </div>
    </section>

    <!-- Savings Calculator -->
    <section class="section" id="calculator">
        <div class="container">
            <div class="calculator-card">
                <div class="calc-header">
                    <span class="section-tag">DOOMSCROLL SAVINGS CALCULATOR</span>
                    <h2>See how much life you reclaim</h2>
                    <p>Calculate your annual hours saved and fitness gains by replacing mindless scrolling with Unlock missions.</p>
                </div>

                <div class="calc-body">
                    <div class="calc-input-group">
                        <label for="hoursSlider">Current daily social media screen time: <span id="hoursLabel" class="calc-highlight">3 hours / day</span></label>
                        <input type="range" id="hoursSlider" min="1" max="8" value="3" step="0.5" class="calc-slider">
                    </div>

                    <div class="calc-results-grid">
                        <div class="calc-result-box">
                            <span class="calc-number" id="annualHoursSaved">547 hrs</span>
                            <span class="calc-unit">Saved per year</span>
                            <span class="calc-sub">Equivalent to 22 entire days reclaimed</span>
                        </div>
                        <div class="calc-result-box">
                            <span class="calc-number" id="annualSquats">7,300</span>
                            <span class="calc-unit">Squats completed</span>
                            <span class="calc-sub">Significant lower-body hypertrophy</span>
                        </div>
                        <div class="calc-result-box">
                            <span class="calc-number" id="annualBooks">27 books</span>
                            <span class="calc-unit">Books you could read</span>
                            <span class="calc-sub">With your reclaimed cognitive focus</span>
                        </div>
                    </div>
                </div>
            </div>
        </div>
    </section>

    <!-- Privacy Section -->
    <section class="section bg-surface" id="privacy">
        <div class="container privacy-container">
            <div class="privacy-badge">🔒 ZERO-CLOUD PRIVACY</div>
            <h2>Your camera stays your business. Forever.</h2>
            <p>
                Unlike apps that stream video to remote cloud servers, Unlock runs Google ML Kit Pose Detection entirely within your phone's memory. No frame of video or photograph is ever saved, logged, or uploaded over the network.
            </p>
            <div class="privacy-points">
                <div class="p-point">✓ On-device inference only</div>
                <div class="p-point">✓ Works 100% offline with zero data connection</div>
                <div class="p-point">✓ No telemetry of biometric vectors</div>
            </div>
        </div>
    </section>

    <!-- Pricing Section -->
    <section class="section" id="pricing">
        <div class="container">
            <div class="section-header">
                <span class="section-tag">SIMPLE PRICING</span>
                <h2 class="section-title">Invest in your focus</h2>
                <p class="section-sub">Start free with core missions. Upgrade to Pro for unlimited apps, custom schedules, and advanced analytics.</p>
            </div>

            <div class="pricing-grid">
                <!-- Free Plan -->
                <div class="pricing-card">
                    <h3 class="plan-name">Unlock Free</h3>
                    <div class="plan-price">$0 <span>/ forever</span></div>
                    <p class="plan-desc">Essential loop to conquer your primary addiction.</p>
                    <ul class="plan-features">
                        <li>✓ Up to 3 locked apps</li>
                        <li>✓ 20 Squats &amp; Guided Breathing missions</li>
                        <li>✓ Daily Time Wallet counter</li>
                        <li>✓ Emergency unlock protocol</li>
                    </ul>
                    <a href="#download" class="btn-outline">Download Free</a>
                </div>

                <!-- Pro Plan -->
                <div class="pricing-card featured">
                    <div class="featured-badge">MOST POPULAR</div>
                    <h3 class="plan-name">Unlock Pro</h3>
                    <div class="plan-price">$29.99 <span>/ year ($2.50/mo)</span></div>
                    <p class="plan-desc">Includes 7-day free trial. Or $4.99/mo billed monthly.</p>
                    <ul class="plan-features">
                        <li>✓ <strong>Unlimited</strong> locked apps &amp; games</li>
                        <li>✓ <strong>All 5 missions</strong> (Squats, Push-ups, Steps, Reading, Breath)</li>
                        <li>✓ Custom focus schedules (e.g. lock 9 AM–11 PM only)</li>
                        <li>✓ Advanced screen time analytics &amp; streak charts</li>
                        <li>✓ Home screen lock widgets</li>
                    </ul>
                    <a href="#download" class="btn-primary">Start 7-Day Free Trial →</a>
                </div>
            </div>
        </div>
    </section>

    <!-- FAQ Section -->
    <section class="section bg-surface">
        <div class="container faq-container">
            <div class="section-header">
                <h2 class="section-title">Frequently Asked Questions</h2>
            </div>

            <div class="faq-list">
                <div class="faq-item">
                    <h4>What if I have an emergency and need an app immediately?</h4>
                    <p>Unlock includes a built-in Emergency Unlock. You must wait 60 seconds and type "I choose to break my streak". It resets your daily streak to zero and unlocks your phone for 15 minutes. Limited to 2 per day.</p>
                </div>
                <div class="faq-item">
                    <h4>Can I cheat the squat counter?</h4>
                    <p>No. ML Kit calculates the relative geometric angle between your hip, knee, and ankle joints. If you merely bob your head or bend your neck, the counter will not advance. You must descend until your thighs are parallel to the floor.</p>
                </div>
                <div class="faq-item">
                    <h4>Does the background service drain battery?</h4>
                    <p>Unlock uses Android's native AccessibilityService and hardware step counters, which operate at near-zero CPU overhead when you are not actively using your phone.</p>
                </div>
            </div>
        </div>
    </section>

    <!-- Download CTA -->
    <section class="download-section" id="download">
        <div class="container text-center">
            <h2>Ready to reclaim 500 hours of your life?</h2>
            <p>Download Unlock now. Scroll after you've earned it.</p>
            <div class="download-buttons">
                <a href="#" class="btn-primary-lg">Download for Android (Google Play)</a>
            </div>
        </div>
    </section>

    <!-- Footer -->
    <footer class="site-footer">
        <div class="container footer-content">
            <div class="footer-left">
                <span class="footer-brand">Unlock ⚡</span>
                <p>© 2026 Habit-Lock Suite. All rights reserved.</p>
            </div>
            <div class="footer-links">
                <a href="privacy.html">Privacy Policy</a>
                <a href="terms.html">Terms of Service</a>
                <a href="mailto:support@habitlock.com">Contact Support</a>
            </div>
        </div>
    </footer>

    <script src="script.js"></script>
</body>
</html>
"""
write_file("web/index.html", index_html)

# ==========================================
# 2. WEB: styles.css
# ==========================================
styles_css = """/* Unlock — Apple Cupertino Dark Theme */
:root {
    --primary: #22C55E;
    --primary-glow: rgba(34, 197, 94, 0.35);
    --primary-light: #86EFAC;
    --bg-dark: #0B0F17;
    --surface-dark: #121824;
    --surface-card: #1A2234;
    --surface-card-hover: #222D44;
    --border-color: #2A364F;
    --text-primary: #F8FAFC;
    --text-secondary: #94A3B8;
    --text-muted: #64748B;
    --flame: #F97316;
    --font-main: -apple-system, BlinkMacSystemFont, 'Inter', 'SF Pro Display', sans-serif;
}

* {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
}

body.dark-theme {
    background-color: var(--bg-dark);
    color: var(--text-primary);
    font-family: var(--font-main);
    line-height: 1.6;
    overflow-x: hidden;
}

.container {
    max-width: 1200px;
    margin: 0 auto;
    padding: 0 24px;
}

/* Header */
.site-header {
    position: fixed;
    top: 0;
    left: 0;
    right: 0;
    z-index: 100;
    background: rgba(11, 15, 23, 0.75);
    backdrop-filter: blur(20px);
    -webkit-backdrop-filter: blur(20px);
    border-bottom: 1px solid var(--border-color);
}

.header-inner {
    max-width: 1200px;
    margin: 0 auto;
    padding: 16px 24px;
    display: flex;
    justify-content: space-between;
    align-items: center;
}

.brand-lockup {
    display: flex;
    align-items: center;
    gap: 10px;
    text-decoration: none;
    color: var(--text-primary);
    font-weight: 800;
    font-size: 20px;
}

.brand-icon {
    font-size: 22px;
}

.nav-links {
    display: flex;
    gap: 32px;
}

.nav-link {
    text-decoration: none;
    color: var(--text-secondary);
    font-size: 14px;
    font-weight: 500;
    transition: color 0.2s;
}

.nav-link:hover {
    color: var(--primary);
}

.btn-primary-sm {
    background: var(--primary);
    color: var(--bg-dark);
    padding: 8px 18px;
    border-radius: 999px;
    font-size: 14px;
    font-weight: 700;
    text-decoration: none;
    transition: transform 0.2s, box-shadow 0.2s;
}

.btn-primary-sm:hover {
    transform: scale(1.05);
    box-shadow: 0 0 20px var(--primary-glow);
}

/* Hero Section */
.hero-section {
    padding: 140px 0 80px;
    position: relative;
}

.hero-grid {
    display: grid;
    grid-template-columns: 1.2fr 0.8fr;
    gap: 60px;
    align-items: center;
}

.hero-pill {
    display: inline-block;
    background: rgba(34, 197, 94, 0.12);
    border: 1px solid var(--primary);
    color: var(--primary);
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 0.08em;
    padding: 6px 14px;
    border-radius: 999px;
    margin-bottom: 24px;
}

.hero-title {
    font-size: 58px;
    font-weight: 800;
    line-height: 1.1;
    letter-spacing: -0.02em;
    margin-bottom: 24px;
}

.gradient-text {
    background: linear-gradient(135deg, #22C55E 0%, #86EFAC 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

.hero-subtitle {
    font-size: 18px;
    color: var(--text-secondary);
    line-height: 1.6;
    margin-bottom: 36px;
}

.hero-ctas {
    display: flex;
    gap: 16px;
    margin-bottom: 48px;
}

.btn-primary {
    background: var(--primary);
    color: var(--bg-dark);
    padding: 16px 32px;
    border-radius: 14px;
    font-size: 16px;
    font-weight: 700;
    text-decoration: none;
    display: inline-block;
    transition: all 0.2s;
}

.btn-primary:hover {
    transform: translateY(-2px);
    box-shadow: 0 8px 30px var(--primary-glow);
}

.btn-secondary {
    background: var(--surface-card);
    border: 1px solid var(--border-color);
    color: var(--text-primary);
    padding: 16px 28px;
    border-radius: 14px;
    font-size: 16px;
    font-weight: 600;
    text-decoration: none;
    transition: background 0.2s;
}

.btn-secondary:hover {
    background: var(--surface-card-hover);
}

.hero-metrics {
    display: flex;
    gap: 24px;
    align-items: center;
}

.metric-val {
    display: block;
    font-size: 24px;
    font-weight: 800;
    color: var(--text-primary);
}

.metric-lbl {
    font-size: 13px;
    color: var(--text-muted);
}

.metric-divider {
    width: 1px;
    height: 36px;
    background: var(--border-color);
}

/* iPhone Mockup */
.iphone-frame {
    width: 320px;
    height: 640px;
    background: #000000;
    border: 10px solid #2A364F;
    border-radius: 48px;
    box-shadow: 0 25px 60px rgba(0, 0, 0, 0.8), 0 0 40px rgba(34, 197, 94, 0.2);
    position: relative;
    margin: 0 auto;
    overflow: hidden;
}

.iphone-notch {
    width: 110px;
    height: 24px;
    background: #000000;
    border-bottom-left-radius: 16px;
    border-bottom-right-radius: 16px;
    position: absolute;
    top: 0;
    left: 50%;
    transform: translateX(-50%);
    z-index: 10;
}

.iphone-screen {
    width: 100%;
    height: 100%;
    background: var(--bg-dark);
    display: flex;
    flex-direction: column;
}

.app-header {
    padding: 8px 24px;
    display: flex;
    justify-content: space-between;
    font-size: 11px;
    color: var(--text-muted);
}

.phone-app-body {
    padding: 16px;
    display: flex;
    flex-direction: column;
    gap: 14px;
}

.phone-top-bar {
    display: flex;
    justify-content: space-between;
    align-items: center;
}

.phone-logo {
    font-weight: 800;
    font-size: 18px;
    color: var(--text-primary);
}

.phone-streak {
    color: var(--flame);
    font-weight: 700;
    font-size: 14px;
}

.phone-wallet-card {
    background: var(--surface-card);
    border-radius: 20px;
    padding: 20px 16px;
    text-align: center;
    border: 1px solid var(--border-color);
}

.phone-card-lbl {
    font-size: 10px;
    font-weight: 700;
    letter-spacing: 0.08em;
    color: var(--text-muted);
}

.phone-wallet-number {
    display: flex;
    justify-content: center;
    align-items: baseline;
    gap: 4px;
    margin: 4px 0 10px;
}

.phone-wallet-number span:first-child {
    font-size: 52px;
    font-weight: 800;
    color: var(--primary);
    line-height: 1;
}

.phone-min-unit {
    font-size: 18px;
    font-weight: 700;
    color: var(--text-secondary);
}

.phone-progress-bg {
    width: 100%;
    height: 6px;
    background: rgba(255, 255, 255, 0.08);
    border-radius: 999px;
    overflow: hidden;
    margin-bottom: 8px;
}

.phone-progress-fill {
    height: 100%;
    background: var(--primary);
    border-radius: 999px;
    transition: width 0.4s ease;
}

.phone-target-text {
    font-size: 11px;
    color: var(--text-muted);
}

.phone-missions-label {
    font-size: 11px;
    font-weight: 700;
    color: var(--text-secondary);
    letter-spacing: 0.05em;
}

.phone-mission-buttons {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 8px;
}

.phone-btn-mission {
    background: var(--surface-dark);
    border: 1px solid var(--border-color);
    border-radius: 12px;
    padding: 10px 8px;
    color: var(--text-primary);
    font-size: 12px;
    font-weight: 600;
    display: flex;
    flex-direction: column;
    align-items: center;
    gap: 4px;
    cursor: pointer;
    transition: all 0.2s;
}

.phone-btn-mission:hover {
    background: var(--surface-card-hover);
    border-color: var(--primary);
}

.badge-earn {
    background: rgba(34, 197, 94, 0.15);
    color: var(--primary);
    font-size: 10px;
    font-weight: 700;
    padding: 2px 6px;
    border-radius: 6px;
}

.phone-live-notice {
    font-size: 11px;
    color: var(--text-muted);
    text-align: center;
    padding: 6px;
    border-radius: 8px;
    background: rgba(255, 255, 255, 0.03);
}

/* Sections */
.section {
    padding: 100px 0;
}

.bg-surface {
    background-color: var(--surface-dark);
}

.section-header {
    text-align: center;
    max-width: 720px;
    margin: 0 auto 60px;
}

.section-tag {
    color: var(--primary);
    font-size: 12px;
    font-weight: 800;
    letter-spacing: 0.1em;
    display: block;
    margin-bottom: 12px;
}

.section-title {
    font-size: 40px;
    font-weight: 800;
    letter-spacing: -0.02em;
    margin-bottom: 16px;
}

.section-sub {
    font-size: 17px;
    color: var(--text-secondary);
}

/* Steps Grid */
.steps-grid {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 24px;
}

.step-card {
    background: var(--surface-card);
    border: 1px solid var(--border-color);
    border-radius: 20px;
    padding: 32px 24px;
}

.step-num {
    font-size: 36px;
    font-weight: 800;
    color: var(--primary);
    margin-bottom: 16px;
}

.step-title {
    font-size: 18px;
    font-weight: 700;
    margin-bottom: 12px;
}

.step-desc {
    font-size: 14px;
    color: var(--text-secondary);
    line-height: 1.5;
}

/* Missions Grid */
.missions-grid {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 24px;
}

.mission-card {
    background: var(--surface-card);
    border: 1px solid var(--border-color);
    border-radius: 20px;
    padding: 28px;
    display: flex;
    flex-direction: column;
}

.mission-icon {
    font-size: 40px;
    margin-bottom: 16px;
}

.mission-header {
    display: flex;
    justify-content: space-between;
    align-items: baseline;
    margin-bottom: 10px;
}

.mission-header h3 {
    font-size: 18px;
    font-weight: 700;
}

.mission-badge {
    background: rgba(34, 197, 94, 0.15);
    color: var(--primary);
    font-size: 12px;
    font-weight: 700;
    padding: 4px 8px;
    border-radius: 8px;
}

.mission-card p {
    font-size: 14px;
    color: var(--text-secondary);
    margin-bottom: 16px;
    flex-grow: 1;
}

.mission-meta {
    font-size: 12px;
    color: var(--text-muted);
    font-weight: 600;
}

/* Savings Calculator */
.calculator-card {
    background: var(--surface-card);
    border: 1px solid var(--border-color);
    border-radius: 32px;
    padding: 48px;
    max-width: 900px;
    margin: 0 auto;
}

.calc-header {
    text-align: center;
    margin-bottom: 36px;
}

.calc-input-group {
    margin-bottom: 40px;
}

.calc-input-group label {
    display: block;
    font-size: 18px;
    font-weight: 600;
    margin-bottom: 16px;
}

.calc-highlight {
    color: var(--primary);
    font-weight: 800;
}

.calc-slider {
    width: 100%;
    height: 8px;
    background: var(--border-color);
    border-radius: 8px;
    outline: none;
    accent-color: var(--primary);
    cursor: pointer;
}

.calc-results-grid {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 20px;
}

.calc-result-box {
    background: var(--surface-dark);
    border: 1px solid var(--border-color);
    border-radius: 16px;
    padding: 24px;
    text-align: center;
}

.calc-number {
    display: block;
    font-size: 38px;
    font-weight: 800;
    color: var(--primary);
    margin-bottom: 4px;
}

.calc-unit {
    display: block;
    font-size: 14px;
    font-weight: 700;
    color: var(--text-primary);
    margin-bottom: 4px;
}

.calc-sub {
    display: block;
    font-size: 12px;
    color: var(--text-muted);
}

/* Privacy */
.privacy-container {
    text-align: center;
    max-width: 800px;
}

.privacy-badge {
    background: rgba(34, 197, 94, 0.12);
    color: var(--primary);
    display: inline-block;
    padding: 6px 14px;
    border-radius: 999px;
    font-size: 12px;
    font-weight: 800;
    margin-bottom: 16px;
}

.privacy-container h2 {
    font-size: 38px;
    font-weight: 800;
    margin-bottom: 16px;
}

.privacy-container p {
    font-size: 17px;
    color: var(--text-secondary);
    line-height: 1.6;
    margin-bottom: 32px;
}

.privacy-points {
    display: flex;
    justify-content: center;
    gap: 28px;
    font-weight: 600;
    color: var(--primary-light);
}

/* Pricing */
.pricing-grid {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 32px;
    max-width: 860px;
    margin: 0 auto;
}

.pricing-card {
    background: var(--surface-card);
    border: 1px solid var(--border-color);
    border-radius: 24px;
    padding: 40px;
    display: flex;
    flex-direction: column;
    position: relative;
}

.pricing-card.featured {
    border-color: var(--primary);
    box-shadow: 0 0 40px var(--primary-glow);
}

.featured-badge {
    position: absolute;
    top: -12px;
    right: 28px;
    background: var(--primary);
    color: var(--bg-dark);
    font-size: 11px;
    font-weight: 800;
    letter-spacing: 0.08em;
    padding: 4px 12px;
    border-radius: 999px;
}

.plan-name {
    font-size: 22px;
    font-weight: 800;
    margin-bottom: 8px;
}

.plan-price {
    font-size: 44px;
    font-weight: 800;
    margin-bottom: 12px;
}

.plan-price span {
    font-size: 16px;
    font-weight: 500;
    color: var(--text-muted);
}

.plan-desc {
    font-size: 14px;
    color: var(--text-secondary);
    margin-bottom: 24px;
}

.plan-features {
    list-style: none;
    margin-bottom: 32px;
    flex-grow: 1;
}

.plan-features li {
    font-size: 14px;
    color: var(--text-secondary);
    margin-bottom: 12px;
}

.btn-outline {
    border: 1px solid var(--border-color);
    color: var(--text-primary);
    padding: 14px;
    border-radius: 12px;
    text-align: center;
    text-decoration: none;
    font-weight: 700;
}

/* FAQ */
.faq-container {
    max-width: 760px;
}

.faq-list {
    display: flex;
    flex-direction: column;
    gap: 16px;
}

.faq-item {
    background: var(--surface-card);
    border: 1px solid var(--border-color);
    border-radius: 16px;
    padding: 24px;
}

.faq-item h4 {
    font-size: 17px;
    font-weight: 700;
    margin-bottom: 8px;
}

.faq-item p {
    font-size: 14px;
    color: var(--text-secondary);
    line-height: 1.5;
}

/* Download Section */
.download-section {
    padding: 100px 0;
    text-align: center;
}

.download-section h2 {
    font-size: 40px;
    font-weight: 800;
    margin-bottom: 12px;
}

.download-section p {
    font-size: 18px;
    color: var(--text-secondary);
    margin-bottom: 32px;
}

.btn-primary-lg {
    background: var(--primary);
    color: var(--bg-dark);
    padding: 20px 48px;
    border-radius: 16px;
    font-size: 18px;
    font-weight: 800;
    text-decoration: none;
    display: inline-block;
    transition: transform 0.2s, box-shadow 0.2s;
}

.btn-primary-lg:hover {
    transform: translateY(-2px);
    box-shadow: 0 10px 40px var(--primary-glow);
}

/* Footer */
.site-footer {
    border-top: 1px solid var(--border-color);
    padding: 40px 0;
    color: var(--text-muted);
    font-size: 14px;
}

.footer-content {
    display: flex;
    justify-content: space-between;
    align-items: center;
}

.footer-brand {
    font-weight: 800;
    color: var(--text-primary);
    font-size: 18px;
}

.footer-links {
    display: flex;
    gap: 24px;
}

.footer-links a {
    color: var(--text-muted);
    text-decoration: none;
}

.footer-links a:hover {
    color: var(--primary);
}

@media (max-width: 900px) {
    .hero-grid { grid-template-columns: 1fr; }
    .steps-grid { grid-template-columns: 1fr; }
    .missions-grid { grid-template-columns: 1fr; }
    .calc-results-grid { grid-template-columns: 1fr; }
    .pricing-grid { grid-template-columns: 1fr; }
}
"""
write_file("web/styles.css", styles_css)

# ==========================================
# 3. WEB: script.js
# ==========================================
script_js = """/**
 * Unlock Web Simulation & Interactive Logic
 */

document.addEventListener("DOMContentLoaded", () => {
    // 1. Interactive iPhone Simulator State
    let walletMinutes = 15;
    let streakDays = 4;
    const walletEl = document.getElementById("phoneWalletMinutes");
    const progressEl = document.getElementById("phoneProgressFill");
    const noticeEl = document.getElementById("phoneNotice");
    const streakEl = document.getElementById("phoneStreakDisplay");

    window.simulateMission = function(type, reward) {
        walletMinutes += reward;
        streakDays++;
        
        walletEl.textContent = walletMinutes;
        streakEl.textContent = `${streakDays}d 🔥`;
        
        const pct = Math.min(100, Math.round((walletMinutes / 60) * 100));
        progressEl.style.width = `${pct}%`;
        
        const labels = {
            squats: "Completed 20 Squats! +15m earned.",
            steps: "Completed 500 Steps! +10m earned.",
            breathe: "Completed 2-min Breath! +5m earned.",
            read: "Completed 5-min Reading! +10m earned."
        };

        noticeEl.textContent = labels[type] || `+${reward}m credited to wallet!`;
        noticeEl.style.color = "#22C55E";

        setTimeout(() => {
            noticeEl.textContent = "Tap any mission above to test the time wallet!";
            noticeEl.style.color = "#94A3B8";
        }, 3500);
    };

    // 2. Doomscroll Savings Calculator
    const slider = document.getElementById("hoursSlider");
    const hoursLabel = document.getElementById("hoursLabel");
    const annualHoursEl = document.getElementById("annualHoursSaved");
    const annualSquatsEl = document.getElementById("annualSquats");
    const annualBooksEl = document.getElementById("annualBooks");

    function updateCalculator() {
        if (!slider) return;
        const currentHours = parseFloat(slider.value);
        hoursLabel.textContent = `${currentHours} hours / day`;

        // Assuming Unlock cuts 50% of mindless scrolling
        const savedHoursPerDay = currentHours * 0.5;
        const annualSaved = Math.round(savedHoursPerDay * 365);
        const squats = Math.round(savedHoursPerDay * 20 * 365 / 2); // ~10 squats per saved hour ratio
        const books = Math.round(annualSaved / 20); // 20 hours per book

        annualHoursEl.textContent = `${annualSaved.toLocaleString()} hrs`;
        annualSquatsEl.textContent = `${squats.toLocaleString()}`;
        annualBooksEl.textContent = `${books} books`;
    }

    if (slider) {
        slider.addEventListener("input", updateCalculator);
        updateCalculator();
    }
});
"""
write_file("web/script.js", script_js)

# ==========================================
# 4. WEB: privacy.html
# ==========================================
privacy_html = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Privacy Policy — Unlock</title>
    <link rel="stylesheet" href="styles.css">
    <style>
        .legal-body { max-width: 800px; margin: 120px auto 80px; padding: 0 24px; color: var(--text-primary); }
        .legal-body h1 { font-size: 40px; margin-bottom: 24px; color: var(--primary); }
        .legal-body h2 { font-size: 22px; margin-top: 36px; margin-bottom: 12px; color: var(--text-primary); }
        .legal-body p { margin-bottom: 16px; color: var(--text-secondary); line-height: 1.7; }
        .legal-body ul { margin-left: 20px; margin-bottom: 20px; color: var(--text-secondary); }
        .legal-body li { margin-bottom: 8px; }
    </style>
</head>
<body class="dark-theme">
    <header class="site-header">
        <div class="header-inner">
            <a href="index.html" class="brand-lockup">
                <span class="brand-icon">⚡</span>
                <span class="brand-name">Unlock</span>
            </a>
            <a href="index.html" class="btn-primary-sm">← Back to App</a>
        </div>
    </header>

    <main class="legal-body">
        <h1>Privacy Policy</h1>
        <p><strong>Effective Date: October 13, 2026</strong></p>

        <p>Unlock ("we", "our", or "us") is committed to protecting your privacy. Our core engineering principle is <strong>100% on-device processing</strong>. We believe your movement, your camera feed, and your habit data belong solely to you.</p>

        <h2>1. Zero Camera Data Collection</h2>
        <p>When you use Unlock's squat or push-up verification missions, the camera stream is analyzed in real time on your device using Google ML Kit Pose Detection. <strong>No video or photographs are ever saved, stored on disk, or transmitted across the internet.</strong></p>

        <h2>2. Accessibility Service Usage</h2>
        <p>Unlock utilizes Android's <code>AccessibilityService</code> API solely to detect when a locked app is brought to the foreground. This data is processed transiently in device memory to enforce the time wallet shield and is never logged or transmitted.</p>

        <h2>3. Local Data Storage</h2>
        <p>Your streak count, daily screen time goals, and completed mission tallies are stored in an encrypted local SQLite database on your device.</p>

        <h2>4. Contact Us</h2>
        <p>Questions? Reach out to our privacy engineering team at: <strong>privacy@habitlock.com</strong>.</p>
    </main>
</body>
</html>
"""
write_file("web/privacy.html", privacy_html)

# ==========================================
# 5. WEB: terms.html
# ==========================================
terms_html = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Terms of Service — Unlock</title>
    <link rel="stylesheet" href="styles.css">
    <style>
        .legal-body { max-width: 800px; margin: 120px auto 80px; padding: 0 24px; color: var(--text-primary); }
        .legal-body h1 { font-size: 40px; margin-bottom: 24px; color: var(--primary); }
        .legal-body h2 { font-size: 22px; margin-top: 36px; margin-bottom: 12px; color: var(--text-primary); }
        .legal-body p { margin-bottom: 16px; color: var(--text-secondary); line-height: 1.7; }
        .legal-body ul { margin-left: 20px; margin-bottom: 20px; color: var(--text-secondary); }
        .legal-body li { margin-bottom: 8px; }
    </style>
</head>
<body class="dark-theme">
    <header class="site-header">
        <div class="header-inner">
            <a href="index.html" class="brand-lockup">
                <span class="brand-icon">⚡</span>
                <span class="brand-name">Unlock</span>
            </a>
            <a href="index.html" class="btn-primary-sm">← Back to App</a>
        </div>
    </header>

    <main class="legal-body">
        <h1>Terms of Service</h1>
        <p><strong>Effective Date: October 13, 2026</strong></p>

        <h2>1. Medical & Physical Fitness Disclaimer</h2>
        <p>Unlock encourages physical movement such as squats and push-ups. You are solely responsible for ensuring you are physically capable of performing these movements. Consult a medical professional before starting any new exercise routine. Unlock is not liable for injury resulting from movement missions.</p>

        <h2>2. Subscriptions & Billing</h2>
        <p>Unlock Pro offers optional auto-renewing subscriptions ($4.99/month or $29.99/year). Annual plans include a 7-day free trial. Payment is charged through Google Play. You can cancel at any time in your Google Play Store settings.</p>

        <h2>3. Emergency Unlock</h2>
        <p>Unlock provides an emergency unlock protocol to ensure you are never prevented from accessing critical utilities or urgent communications. The emergency unlock requires a 60-second delay and resets your daily streak.</p>
    </main>
</body>
</html>
"""
write_file("web/terms.html", terms_html)

# ==========================================
# 6. WEB: robots.txt & sitemap.xml
# ==========================================
robots_txt = """User-agent: *
Allow: /
Sitemap: https://unlockapp.com/sitemap.xml
"""
write_file("web/robots.txt", robots_txt)

sitemap_xml = """<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
  <url><loc>https://unlockapp.com/</loc><priority>1.0</priority></url>
  <url><loc>https://unlockapp.com/privacy.html</loc><priority>0.5</priority></url>
  <url><loc>https://unlockapp.com/terms.html</loc><priority>0.5</priority></url>
</urlset>
"""
write_file("web/sitemap.xml", sitemap_xml)

# ==========================================
# 7. ROOT: PLAY_STORE_LISTING.md
# ==========================================
play_store_listing = """# Google Play Store Listing — Unlock

## App Title (30 chars)
**Unlock: Earn Screen Time**

## Short Description (80 chars)
**Lock distracting apps until you complete healthy movement and focus missions.**

## Full Description (4,000 characters)

The average person checks their phone 96 times a day and loses over 3.5 hours to passive doomscrolling. 

Willpower alone isn't enough when algorithms are designed to exploit your dopamine. Unlock changes the rules: **Scroll after you've earned it.**

### ⚡ HOW UNLOCK WORKS
1. **Choose Your Distracting Apps:** Pick Instagram, TikTok, YouTube, X, Reddit, or mobile games.
2. **The Uncompromising Shield:** When you reflexively tap a locked app, Unlock's shield blocks access. Your time wallet is empty.
3. **Complete a Quick Mission:** Do 20 squats in front of your front camera, walk 500 steps, or take 2 minutes of guided breathing.
4. **Scroll 100% Guilt-Free:** Completing a mission credits minutes directly to your Time Wallet. Apps unlock until your wallet runs out—then lock again.

---

### 🏋️ 5 VERIFIED ON-DEVICE MISSIONS
- **20 Squats:** Google ML Kit Pose Detection analyzes skeletal joint angles in real time. Reps only count when hips drop below knee level.
- **10 Push-ups:** Camera tracks elbow flexion and straight plank form.
- **500 Steps:** Hardware pedometer tracker gets you moving on your feet.
- **5-Min Focused Reading:** Curated neuroscience micro-essays with stillness accelerometer check.
- **Guided 4-7-8 Breathing:** Smooth haptic breathing circle to reset your nervous system.

---

### 🔒 ZERO-CLOUD PRIVACY GUARANTEE
Your body and your camera feed are strictly your business.
- All computer vision pose detection runs **100% locally on your device**.
- **Zero video, frames, or pictures are ever recorded, saved, or uploaded.**
- Works fully offline without internet connectivity.

---

### 🚨 EMERGENCY UNLOCK
Never worry about being locked out of emergency tasks. Unlock includes a 60-second penalty delay and confirmation sentence that grants 15 minutes of emergency access while preserving accountability.

---

### 👑 UNLOCK PRO FEATURES
- Unlimited locked apps and games
- Full mission catalog access
- Focus schedules (exempt apps during work hours, enforce locks in evening)
- Advanced screen-time savings analytics and streak trends

Turn your doomscrolling reflex into daily physical strength and mental clarity. **Download Unlock today.**

---

## Category & ASO Tags
- **Category:** Productivity / Health & Fitness
- **Keywords:** app blocker, doomscrolling, screen time limit, habit tracker, workout lock, squat counter, focus timer, digital detox
"""
write_file("PLAY_STORE_LISTING.md", play_store_listing)

# ==========================================
# 8. ROOT: LAUNCH_CHECKLIST.md
# ==========================================
launch_checklist = """# Launch Checklist — App 01: Unlock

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
"""
write_file("LAUNCH_CHECKLIST.md", launch_checklist)

# ==========================================
# 9. ROOT: README.md
# ==========================================
readme_md = """# App 01: Unlock — Scroll After You've Earned It

> **The 10 Habit-Lock Applications Suite — App #01**  
> *Lock distracting apps until you complete healthy movement and focus missions.*

---

## Project Structure
- `android/`: Native Android Kotlin application with CameraX ML Kit Pose Detection, Accessibility app interceptor, SQLite time wallet, and 11 activities.
- `web/`: Apple Cupertino design marketing website with interactive iPhone mockup, live mission simulator, and annual savings calculator.
- `PLAY_STORE_LISTING.md`: 4,000-character store listing, keywords, and privacy answers.
- `LAUNCH_CHECKLIST.md`: Step-by-step launch day testing and release guide.

---

## Android Build Instructions
```bash
cd android
./gradlew assembleDebug
```
The debug APK is output to: `android/app/build/outputs/apk/debug/app-debug.apk`

---

## Web Storefront
Open `web/index.html` in any browser or launch:
```bash
cd web
python -m http.server 8080
```
Visit `http://localhost:8080` to experience the live Apple-style product showcase.
"""
write_file("README.md", readme_md)

print("Part 4 (Web & Launch Kit): Generated successfully!")
