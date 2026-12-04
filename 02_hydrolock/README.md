# HydroLock — Native Android App & Apple-Design Landing Page

> **Your phone stays thirsty until you drink.**  
> *Hydration lock: apps lock if you ignore your water reminder.*

---

## Overview
This repository folder contains the complete, self-contained project for **HydroLock**:
- `android/`: Native Android Kotlin application with accessibility app interceptor and `WaterPhotoVerifier`.
- `web/`: Apple Cupertino aesthetic landing website with interactive iPhone simulator and rich SEO tags.
- `APP_SPEC.md`: Complete functional specification and prompt blueprint.

---

## Android Project Setup

### Prerequisites
- Android Studio Ladybug (2024.2+) or CLI Android SDK
- JDK 17
- Android SDK Platform 35

### Required Android Permissions
1. **Appear on Top (Overlay):** Settings > Apps > Special App Access > Display over other apps.
2. **Accessibility Service:** Settings > Accessibility > HydroLock App Lock.
3. **Usage Access:** Settings > Security > Usage Access.
4. **Camera / Sensors:** Granted inside the app for mission verification.

### Build & Run
```bash
cd android
./gradlew assembleDebug
```

---

## Web Landing Page Setup

The web folder contains a standalone, zero-dependency Apple Cupertino design landing page.

```bash
cd web
# Open index.html directly in any web browser, or serve with:
python -m http.server 8080
```
Open [http://localhost:8080](http://localhost:8080) to view the Apple-style landing page with live interactive device mockup.
