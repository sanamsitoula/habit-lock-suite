# App 01: Unlock — Scroll After You've Earned It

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
