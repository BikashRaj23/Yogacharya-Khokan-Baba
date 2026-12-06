# Yogacharya Khokan Baba — Official Mobile-Friendly YouTube App

A modern, YouTube-themed Progressive Web App (PWA) built for **Yogacharya Khokan Baba** (`@YogacharyaKhokanBaba`), supporting **iPhone (iOS Safari)**, **Android (Chrome)**, and desktop browsers.

## Features
- **YouTube-Style Mobile UI**: Dark & Light themes, top search bar, category chips, and a fixed bottom navigation bar (**Home**, **Videos**, **Playlists**, **About**).
- **In-App YouTube Player (Counts Views)**: Uses the official YouTube IFrame Player API (`playsinline=1&enablejsapi=1`) so videos and playlists play directly inside the app and YouTube counts views normally.
- **Interactive Video Chapters**: Tap any chapter timestamp to jump directly to that part of the yoga practice.
- **Curated Playlists & Shorts**: Includes all 6 official channel playlists and a dedicated Shorts shelf.
- **iPhone & Android PWA Ready**: Includes `manifest.json`, `sw.js`, safe-area viewport handling, and app icons so visitors can tap **Add to Home Screen**.

## Deploy Live on GitHub Pages (Free)
1. Create a new repository on GitHub (e.g., `yogacharya-khokan-baba-app`).
2. Upload all files from this folder (`index.html`, `manifest.json`, `sw.js`, `icons/`, `.nojekyll`, `README.md`, `LICENSE`) to the repository's `main` branch.
3. Go to **Settings → Pages** in your GitHub repository.
4. Under **Build and deployment → Source**, select **Deploy from a branch**, choose `main` and `/ (root)`, then click **Save**.
5. Your live mobile app URL (`https://<your-username>.github.io/<repo-name>/`) will be ready in ~1 minute.
