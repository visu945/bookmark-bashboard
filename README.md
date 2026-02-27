# Browser Bookmark Dashboard

A premium, unified dashboard for viewing and searching bookmarks from Google Chrome and Microsoft Edge.

## 📂 Project Structure
- **`setup_dashboard.bat`**: Root installer. Creates a Desktop shortcut and performs initial extraction.
- **`refresh_bookmarks.bat`**: Root updater. Re-runs the extraction script to update the dashboard.
- **`dashboard/`**: Contains the web interface.
  - `index.html`: Main dashboard UI.
  - `styles.css`: Modern glassmorphism styling.
  - `bookmarks.js`: Extracted bookmark data (generated).
- **`scripts/`**: Contains the backend logic.
  - `extract_bookmarks.py`: Python script to parse Chrome/Edge Bookmarks JSON files.

## ✅ Completed Tasks
- [x] Cross-browser bookmark extraction logic (Chrome & Edge).
- [x] UI/UX design with dark mode and glassmorphism.
- [x] Security fix for local file loading using JavaScript variables.
- [x] Structured packaging with separate frontend/backend folders.
- [x] One-click installation and refresh scripts for Windows.

## 🛠️ Implementation Details
- **Backend (Python)**: Uses `glob` and `os` to locate browser profiles and `json` to parse the nested bookmark roots (`bookmark_bar`, `other`, `synced`).
- **Frontend (Web)**: Uses Vanilla CSS for styling (Flexbox/Grid) and Vanilla JS for search filtering and rendering. Static data is loaded via `bookmarks.js` to bypass CORS restrictions for `file://` protocols.
- **Automation (Windows Batch)**: Uses PowerShell commands to create Desktop `.lnk` shortcuts with absolute paths derived dynamically.

## 🧠 Knowledge Required
To maintain or extend this project, you should understand:
1. **Browser Profile Structure**: Knowing where Chrome and Edge store their `User Data` (typically in `%LOCALAPPDATA%`).
2. **JSON Data Mapping**: Understanding the nested structure of browser bookmark files.
3. **Vanilla Web Development**: Basic HTML/CSS/JS for UI modifications.
4. **Windows Environment Variables**: Understanding how `%~dp0` and `$env:LOCALAPPDATA` work for portability.
5. **CORS & Local Files**: Understanding why `bookmarks.js` is used instead of a standard `fetch` call for local deployments.

## 🚀 Getting Started
1. Run `setup_dashboard.bat`.
2. Open the **Bookmarks Dashboard** link created on your Desktop.
