# JARVIS AI — Starter Kit (MVP 1.0)

Yeh beginner-friendly starter kit hai. Is version mein:
- Android app: Jetpack Compose chat UI
- Offline/local demo replies: backend band ho tab bhi chat UI kaam karta hai
- Optional cloud backend: FastAPI endpoint
- OpenAI API key sirf backend `.env` mein rahegi, Android app mein nahi

## Zaroori cheezein
1. Computer/laptop (Windows, macOS ya Linux)
2. Android Studio (latest stable)
3. Android phone + USB cable, ya Android Emulator
4. Python 3.10+ (sirf backend ke liye; local demo app ke liye optional)

Android Studio download: https://developer.android.com/studio

## Step A — Android project banao
1. Android Studio kholo → New Project → Empty Activity.
2. Name: `JARVIS AI`
3. Package name: `com.example.jarvisai`
4. Language: Kotlin
5. Minimum SDK: API 23 ya higher.
6. Finish, phir Gradle sync complete hone do.

## Step B — App code copy karo
1. Is kit ke `android/app/src/main/AndroidManifest.xml` ko apne project ke `app/src/main/AndroidManifest.xml` se replace karo.
2. Is kit ke `android/app/src/main/java/com/example/jarvisai/MainActivity.kt` ko same path par copy karo.
3. Apne app module ke `app/build.gradle.kts` mein neeche diye dependencies add karo. Existing `plugins {}` aur `android {}` blocks ko Android Studio template se rehne do.

```kotlin
dependencies {
    val composeBom = platform("androidx.compose:compose-bom:2026.12.00")
    implementation(composeBom)
    implementation("androidx.activity:activity-compose:1.13.0")
    implementation("androidx.compose.ui:ui")
    implementation("androidx.compose.ui:ui-tooling-preview")
    implementation("androidx.compose.material3:material3")
    implementation("androidx.compose.foundation:foundation")
    implementation("org.jetbrains.kotlinx:kotlinx-coroutines-android:1.10.2")
    debugImplementation("androidx.compose.ui:ui-tooling")
}
```

4. Sync Project with Gradle Files.
5. Run ▶ dabao.

Compose BOM version official Android docs ke current stable setup page se liya gaya hai. Agar Android Studio kisi dependency ka newer compatible version suggest kare, uske generated template ko preference do.

## Step C — Phone par run karo
- Phone Settings → About phone → Build number par 7 taps → Developer options.
- Developer options mein USB debugging ON karo.
- USB se phone connect karo, prompt aaye to Allow karo.
- Android Studio ke device dropdown mein phone select karke Run dabao.

Emulator use kar rahe ho to Android Studio → Device Manager → Create Device.

## Step D — Offline/local demo
App by default backend ko `http://10.0.2.2:8000` par contact karne ki koshish karega (Android Emulator ke liye).
Backend available na ho to app automatic local demo reply dikhayega. Isliye pehle UI bina API key ke test kar sakte ho.

## Step E — Optional backend chalao
Terminal mein `backend` folder kholo:

```bash
python -m venv .venv
```

Windows:
```powershell
.venv\Scripts\activate
```

macOS/Linux:
```bash
source .venv/bin/activate
```

Install:
```bash
pip install -r requirements.txt
```

Server start:
```bash
uvicorn main:app --host 0.0.0.0 --port 8000 --reload
```

Emulator se app ka `10.0.2.2` address host computer ko point karta hai.

Physical Android phone par:
1. Phone aur computer same Wi-Fi par hon.
2. Computer ka local IPv4 address dekho (example `192.168.1.20`).
3. `MainActivity.kt` mein `JARVIS_API_BASE_URL` ko `http://192.168.1.20:8000` karo.
4. App ko dobara run karo. Firewall mein port 8000 allow karna pad sakta hai.

## Step F — Cloud AI enable karna (optional; API usage may cost money)
1. Backend folder mein `.env.example` ko `.env` naam se copy karo.
2. `OPENAI_API_KEY` mein apni API key rakho.
3. `OPENAI_MODEL` ko apne account ke liye available model se set karo.
4. Backend restart karo.

IMPORTANT:
- ChatGPT subscription aur API billing alag hoti hain.
- API key kabhi Android app source code, APK, GitHub ya kisi public place mein mat rakho.
- API use karne se pehle billing/usage limits check karo.
- `.env` ko Git mein commit mat karna.

## Project structure
```text
JARVIS_AI_Starter_Kit/
├── README_HI.md
├── android/
│   └── app/src/main/
│       ├── AndroidManifest.xml
│       └── java/com/example/jarvisai/MainActivity.kt
└── backend/
    ├── main.py
    ├── requirements.txt
    └── .env.example
```

## MVP ki current limitations
- Local demo replies real LLM intelligence nahi hain; yeh UI aur offline fallback test karne ke liye hain.
- Backend optional hai. API key ke bina backend local demo response dega.
- Wake word, always-on listening, phone-wide control, persistent memory, camera, PDF parsing aur scheduled automations next milestones hain.
- Android background restrictions aur permissions ko bypass nahi kiya jayega.
