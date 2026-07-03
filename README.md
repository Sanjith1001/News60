# ⏱️ News in 60 Seconds

An AI-powered, geolocated daily news briefing aggregator inspired by the mechanics of Dailyhunt. Designed for busy professionals, it pulls verified news articles, summarizes them into a 60-second point-wise briefing, and offers interactive deep-dives and voice narration.

---

## ✨ Features

*   **🗺️ Geographic Scopes:** Read briefings at the **World**, **India**, **State** (e.g., Tamil Nadu, Maharashtra), or **District/City** (e.g., Chennai, Mumbai, Visakhapatnam) levels.
*   **🔍 Verified Sources Only:** News fetching is filtered against a whitelist of trusted mainstream publications (Reuters, BBC, The Hindu, Times of India, etc.) to ensure factual correctness.
*   **📋 Point-wise Briefings:** Briefings are formatted as 3–4 high-impact bullet points with greetings (like "Good morning") removed for maximum reading efficiency.
*   **💡 AI Takeaways Modal:** Click on any news card to open a glassmorphic popup modal and view a 3-bullet AI analysis of the article's key details.
*   **🗣️ Text-to-Speech (TTS) Narration:** Listen to briefings spoken aloud. Speech rates are dynamically adjusted to fit a 60-second progress bar, and voices automatically adapt to local accents (including **Telugu `te-IN`**, English, Spanish, French, and German).
*   **🎨 Premium Glassmorphism UI:** A modern dark-themed dashboard featuring floating blur elements, responsive grid controls, and loading skeletons.
*   **🛡️ Robust Mock Fallback:** Fully operational out-of-the-box! If API keys are absent, the application simulates geo-targeted articles and summaries.

---

## 📁 Project Structure

```text
news-in-60-seconds/
├── backend/
│   ├── main.py                 # FastAPI server, endpoints, CORS, static routes
│   ├── requirements.txt        # Python packages
│   ├── .env                    # Persistent API credentials file
│   ├── models/
│   │   └── user_prefs.json     # User preferences store (scope, state, language, etc.)
│   └── services/
│       ├── news_fetcher.py     # Geo-query news aggregation & whitelists
│       └── ai_summarizer.py    # Gemini 2.5 Flash summary & deep-dive templates
└── frontend/
    ├── index.html              # Main web layout, modal overlays
    ├── styles.css              # Glassmorphic themes & animations
    └── app.js                  # Cascade location logic, preference sync, TTS
```

---

## 🚀 Getting Started

### 1. Backend Setup
1.  Navigate to the `backend/` folder in your terminal.
2.  Install Python dependencies:
    ```bash
    pip install -r requirements.txt
    ```
3.  Run the FastAPI server using Uvicorn:
    ```bash
    uvicorn main:app --host 127.0.0.1 --port 8000
    ```

### 2. Frontend Launch
1.  Once the server is running, open **[http://127.0.0.1:8000/](http://127.0.0.1:8000/)** in your browser.
2.  Select your scope (World, India, State, or District) and click **Generate 60s Briefing**.
3.  Click on any news story card to view the 3-point AI key takeaways!

---

## 🔑 Activating Live AI Mode

By default, the application runs in **Simulated Mode**. To unlock live, real-time news aggregation and summarization:

1.  Obtain a free developer key from **[NewsAPI.org](https://newsapi.org/)**.
2.  Obtain a free API key from **[Google AI Studio](https://aistudio.google.com/)** (targeting the Gemini 2.5 Flash model).
3.  Click the **API Credentials** gear button in the top-right corner of the website UI.
4.  Enter your keys and click **Save Keys**. The header badge will instantly update to **Live AI Mode** and persist these credentials in `backend/.env`.
