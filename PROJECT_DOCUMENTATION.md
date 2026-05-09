# HerAid - Project Documentation

## Project Overview
**HerAid (Women Support System)** is a comprehensive Flutter and Dart application designed specifically to empower and assist rural Pakistani women. The platform focuses on providing localized (English and Urdu) menstrual health tracking, hygiene education, connection to nearby clinics or NGOs through field workers, and real-time AI-based advisory services. The app bridges the communication and healthcare gap for these women while taking language and literacy constraints into account.

## System Requirements & Technology Stack
- **Framework:** Flutter
- **Language:** Dart (SDK: `^3.9.2`)
- **State Management:** Core Flutter State (`StatefulWidgets` & `ValueNotifiers` / Global State Variables)
- **Backend Services:** Firebase (Auth, Realtime Database, Firestore)
- **External APIs:** 
  - Google Maps API (`google_maps_flutter`) for clinic location mapping
  - Google Gemini API (`generativelanguage`) via HTTP for the "Saheli" AI Assistant
- **Required Device Permissions:** Location (for Google Maps / Clinic tracking), Internet Access.

### Core Dependencies (pubspec.yaml)
- `cupertino_icons` (`^1.0.8`)
- `firebase_core` (`^4.5.0`)
- `firebase_auth` (`^6.2.0`)
- `cloud_firestore` (`^6.1.3`)
- `firebase_database` (`^12.1.4`)
- `http` (`^1.6.0`)
- `google_maps_flutter` (`^2.14.2`)

---

## Project Structure
The application primarily structures its business logic and widget components within `lib/main.dart`. Global states (e.g., Cycle Tracking settings) are maintained at the top-level of the file. Authentication credentials and database mappings are abstracted across various Firebase instances. 

---

## Modules Handled

### 1. Onboarding & Initialization
- **`IntroScreen` & `SplashScreen`:** Animated introduction screens ensuring safe initialization. Supports localization choice (English / Urdu).

### 2. Authentication & User Management
- **`LoginScreen`:** Supports account registration and login via Firebase Authentication (email/password derived from phone numbers). Evaluates fields like Full Name, Phone, and Village/Area.
- **`MeScreen`, `EditProfileScreen`, `LanguageScreen`, `PrivacyScreen`:** Modules dedicated to user profile management, updating localization preferences, privacy settings, and tracking personal progress.

### 3. Dashboard Interface
- **`HomeScreen`:** The central hub post-authentication. Provides instant visibility to the AI Assistant, SOS Emergency alerts, cycle tracker summaries, and today's educational recommendations.
- **Bottom Navigation (`_BottomNav`):** Handles core navigation paths throughout the application context.

### 4. Menstrual Health & Cycle Tracker
- **Global Variables:** Unifies cycle data (`cycleLastPeriod`, `cycleLengthDays`).
- **`CycleTrackerScreen`:** Gives end-users control over period tracking, estimation of the next cycle span, and predicting fertile vs. safe windows.

### 5. AI Advisor ("Saheli")
- **`GeminiService` & `AiChatScreen`:** Integrates the Google Gemini LLM via HTTP. Configured specifically to evaluate the user's literacy level and language context (Roman Urdu, Urdu Script, or English), answering health-oriented questions in real time. 

### 6. Education & Learning
- **`LearnScreen`:** Main directory for learning modules. Promotes hygiene, pad disposal, and dietary choices (e.g., Iron-rich foods).
- **Sub-Modues:** 
  - `ArticleDetailScreen`
  - `VideoLessonScreen`
  - `AudioLessonScreen`

### 7. Interactive Quizzes
- **`QuizScreen` & `QuizCompletionScreen`:** Tests users on the educational materials. Rewards and informs based on hygiene and healthcare knowledge assessment.

### 8. Location & Emergency Services
- **`MapScreen`:** Implements `GoogleMapController` to map user position relative to clinics, welfare setups, or local help sectors.
- **SOS Alerts:** Firebase push instances handling real-time distress signals (`sos_alerts` endpoint block in `HomeScreen`) sending location approximations to local NGOs.

### 9. NGO & Field Worker Ecosystem
- **`AdminDashboard`:** Central tracking metrics for NGOs supporting the platform.
- **`FieldWorkerScreen`:** Distinct operational panel used by registered Field Workers to input offline/online accessible field records and sync with backend systems.

---

## Development Milestones: What has been done?
1. **Initial Architecture:** Fully assembled core widget structure within Flutter (`lib/main.dart` implementation).
2. **Firebase Backend Mapping:** `firebase_options.dart` securely implemented; Auth registration/login and SOS Alert triggers completely sync with Realtime Database.
3. **Generative AI Mapping:** Gemini Assistant functionality built and deployed with system prompts designed around behavioral empathy ("Saheli") and language adaptation limits.
4. **Localization Repair:** Deep codebase enhancements implemented to correct and support extensive Urdu script rendering problems throughout all features using specific `.txt` string replacement patches.
5. **Cycle Computing Algorithms:** Custom cycle length calculations with safety windows completed for `CycleTrackerScreen`.
6. **Feature Rollout (High-Fidelity Mocks):** The application’s user interface perfectly mirrors original UI/UX constraints. Specifically: Custom Plums (`#4A2040`), Roses (`#E8506A`), Sage UI blocks, dynamic font sizes, and intricate splash screen animations.
7. **Field Panel Build-out:** The `FieldWorkerScreen` and Admin instances finalized to offer a dual-sided application flow for users and operators alike.
