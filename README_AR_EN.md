# WISAM COLOR RUSH — Android build project

## Build APK automatically with GitHub Actions
1. Create a GitHub repository named `wisam-color-rush`.
2. Upload the complete contents of this folder to the repository (including the hidden `.github` folder).
3. Open the repository → Actions.
4. Select **Build WISAM COLOR RUSH APK** → **Run workflow** (or wait for the push build).
5. When the run finishes successfully, open the run → Artifacts → download `WISAM-COLOR-RUSH-APK`.
6. Extract the downloaded artifact ZIP; install `app-debug.apk` on Android.

## App details
- App ID: `com.wisamgames.colorrush`
- Display name: `WISAM COLOR RUSH`
- Offline HTML game packaged with Capacitor.
- This workflow creates a debug APK for testing. A signed release APK/AAB requires a signing key and separate release configuration.
