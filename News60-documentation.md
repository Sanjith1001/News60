# ⏱️ News in 60 Seconds

An AI-powered web application that fetches hundreds of top headlines and condenses them into a personalized, one-minute morning briefing based on your favorite topics. 

Built as a "Code in a Day" project, this app demonstrates how to connect real-time data APIs with Large Language Models (LLMs) to create a genuinely useful product.

## ✨ Features

*   **Real-time Aggregation:** Fetches the latest top headlines from the past 24 hours using NewsAPI.
*   **AI Summarization:** Uses Google's Gemini 2.5 Flash model to read article descriptions and write a cohesive, narrative summary designed to take exactly 60 seconds to read (130-150 words).
*   **Personalized Topics:** Users can filter their daily brief by categories like Technology, Business, Science, and Sports.
*   **Minimalist UI:** A distraction-free reading interface built with pure HTML, CSS, and Vanilla JavaScript.

## 🛠️ Tech Stack

*   **Backend:** Python 3, FastAPI, Uvicorn
*   **APIs:** NewsAPI (Aggregation), Google Generative AI / Gemini (Summarization)
*   **Frontend:** HTML5, CSS3, Vanilla JavaScript

## 📁 Project Structure

\`\`\`text
news-in-60-seconds/
├── backend/
│   ├── main.py                 # FastAPI server and endpoint routing
│   ├── requirements.txt        # Python dependencies
│   ├── .env                    # Environment variables (API Keys)
│   └── services/
│       ├── news_fetcher.py     # Logic for interacting with NewsAPI
│       └── ai_summarizer.py    # Logic for prompting the Gemini LLM
└── frontend/
    ├── index.html              # Main user interface
    ├── styles.css              # Typography and layout styling
    └── app.js                  # Frontend logic and API fetching
\`\`\`

## 🚀 Getting Started

Follow these steps to get the project running on your local machine.

### 1. Prerequisites
You will need Python 3.8+ installed on your computer. You also need to claim two free API keys:
*   **NewsAPI Key:** Get one at [https://newsapi.org/](https://newsapi.org/)
*   **Gemini API Key:** Get one at [https://aistudio.google.com/](https://aistudio.google.com/)

### 2. Backend Setup
Open your terminal and navigate to the `backend` folder:

```bash
cd news-in-60-seconds/backend