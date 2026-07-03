# ⏱️ News in 60 Seconds
> **AI-Powered Geolocated News Aggregator & Briefing Broadcaster**

[![FastAPI](https://img.shields.io/badge/Backend-FastAPI-009688.svg?style=flat-square&logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-3776AB.svg?style=flat-square&logo=python&logoColor=white)](https://www.python.org/)
[![Gemini 2.5 Flash](https://img.shields.io/badge/AI_Model-Gemini_2.5_Flash-4285F4.svg?style=flat-square&logo=google-gemini&logoColor=white)](https://aistudio.google.com/)
[![HTML5 & CSS3](https://img.shields.io/badge/Frontend-HTML5_%2F_Vanilla_CSS3-E34F26.svg?style=flat-square&logo=html5&logoColor=white)]()
[![Git](https://img.shields.io/badge/VCS-Git-F05032.svg?style=flat-square&logo=git&logoColor=white)]()

Inspired by the mechanics of Dailyhunt, **News in 60 Seconds** aggregates factual news, translates headlines and cards into the reader's target language, synthesizes it into a point-wise audio-narrated briefing, and provides key deep-dive takeaways.

---

## 🌟 Key Features

*   **🗺️ Dynamic Geo-Targeted Cascades:** 
    *   Filter briefings across **World**, **India**, **State**, and **District/City** tiers.
    *   Includes a comprehensive database mapping **all 28 Indian States & Union Territories** along with their principal districts.
    *   Smart cascade safety locks: The district dropdown displays `-- Select State First --` and is locked until a state is selected.

*   **🌐 Full-Page Language Translation:**
    *   Supports **Telugu (తెలుగు)**, Spanish, French, German, and English.
    *   Unlike simple translators, it translates the **60-second summary paragraph**, the **original publisher article cards**, and the **3-bullet deep dive takeaways** dynamically.

*   **🗣️ Accent-Native Audio Narration:**
    *   Listen to your news read aloud with HTML5 Speech Synthesis.
    *   Accents map automatically to the selected language (e.g., native **`te-IN`** voice accent for Telugu).
    *   The reading speed auto-scales to fit the visual 60-second progress bar.

*   **📋 Point-wise Radiocasts:**
    *   Summaries are generated as direct `•` bullet-point insights.
    *   All greetings ("Good morning", "That completes your broadcast") are automatically stripped out to respect the user's time.

*   **🛡️ Multi-Tier Fallback Resilience:**
    *   Runs in **Simulated Mode** right out-of-the-box using high-quality geolocated mock feeds.
    *   Unlocks **Live AI Mode** immediately when NewsAPI and Gemini credentials are provided.

---

## 📁 Repository Structure

```text
News60/
├── backend/
│   ├── main.py                 # FastAPI routing, user preference states, static servers
│   ├── requirements.txt        # Python package dependencies
│   ├── .env                    # Local API credentials file (Git ignored)
│   ├── models/
│   │   └── user_prefs.json     # Local storage for saving settings (Git ignored)
│   └── services/
│       ├── news_fetcher.py     # Verified publishers whitelists & geo-queries
│       └── ai_summarizer.py    # Gemini 2.5 Flash briefing compiler & translator
├── frontend/
│   ├── index.html              # Outfitted Outfit-font structure, modal overlays
│   ├── styles.css              # Premium dark-mode glassmorphic aesthetics
│   └── app.js                  # Cascade UI event handlers, client settings, TTS
└── .gitignore                  # Keeps keys, caches, and venvs out of version control
```

---

## 🚀 Setup & Installation

### Prerequisite
Ensure you have **Python 3.10+** installed on your system.

### 1. Run the Backend
1. Open your terminal and navigate to the `backend` directory:
   ```bash
   cd backend
   ```
2. Create and activate a Python virtual environment:
   ```bash
   python -m venv .venv
   .venv\Scripts\activate      # On Windows
   source .venv/bin/activate    # On macOS/Linux
   ```
3. Install required libraries:
   ```bash
   pip install -r requirements.txt
   ```
4. Start the server using Uvicorn:
   ```bash
   uvicorn main:app --host 127.0.0.1 --port 8000
   ```

### 2. Launch the Web UI
Open your browser and navigate to **[http://127.0.0.1:8000/](http://127.0.0.1:8000/)** to access the glassmorphism dashboard.

---

## 🔑 Activating Live AI Mode

To load real-time headlines instead of simulated feeds:
1. Obtain a free key from **[NewsAPI.org](https://newsapi.org/)**.
2. Obtain a free Gemini API key from **[Google AI Studio](https://aistudio.google.com/)**.
3. In the Web UI, click **API Credentials** (gear button in the top-right).
4. Enter both keys and click **Save Keys**. The header badge will instantly change to **Live AI Mode**.

---

## 💡 Troubleshooting

*   **Browser showing old states?** 
    *   Do a hard reload (`Ctrl + F5` or `Cmd + Shift + R`) to force the browser to read the new cache-busted `app.js?v=2`.
*   **Audio is not speaking in Telugu?**
    *   Verify that your device has the Telugu text-to-speech voice pack installed in your operating system's settings.
