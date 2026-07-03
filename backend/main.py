from fastapi import FastAPI, HTTPException, Body
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
import json
import os
from pydantic import BaseModel
from typing import List, Optional

# Manual dotenv loader to populate environment variables
def load_env():
    env_path = os.path.join(os.path.dirname(__file__), ".env")
    if os.path.exists(env_path):
        with open(env_path, "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if line and not line.startswith("#") and "=" in line:
                    k, v = line.split("=", 1)
                    os.environ[k.strip()] = v.strip()

load_env()


from services.news_fetcher import fetch_top_news
from services.ai_summarizer import summarize_news, generate_deep_dive

app = FastAPI(title="News in 60 Seconds")

# CORS middleware configuration to prevent frontend issues when running on different hosts
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

PREFS_FILE = os.path.join(os.path.dirname(__file__), "models", "user_prefs.json")

class PreferencesSchema(BaseModel):
    language: str = "en"
    topics: List[str] = []
    sources: List[str] = []
    newsapiKey: Optional[str] = ""
    geminiKey: Optional[str] = ""
    scope: str = "world"
    state: Optional[str] = ""
    district: Optional[str] = ""

class ArticleDetailPayload(BaseModel):
    title: str
    description: str
    language: Optional[str] = "en"

def load_preferences():
    if not os.path.exists(PREFS_FILE):
        os.makedirs(os.path.dirname(PREFS_FILE), exist_ok=True)
        default_prefs = {
            "language": "en",
            "topics": [],
            "sources": [],
            "newsapiKey": "",
            "geminiKey": "",
            "scope": "world",
            "state": "",
            "district": ""
        }
        with open(PREFS_FILE, "w", encoding="utf-8") as f:
            json.dump(default_prefs, f, indent=2)
        return default_prefs
    try:
        with open(PREFS_FILE, "r", encoding="utf-8") as f:
            prefs = json.load(f)
            # Ensure new keys are present
            if "scope" not in prefs:
                prefs["scope"] = "world"
            if "state" not in prefs:
                prefs["state"] = ""
            if "district" not in prefs:
                prefs["district"] = ""
            return prefs
    except Exception:
        return {
            "language": "en",
            "topics": [],
            "sources": [],
            "newsapiKey": "",
            "geminiKey": "",
            "scope": "world",
            "state": "",
            "district": ""
        }

def save_preferences(prefs):
    os.makedirs(os.path.dirname(PREFS_FILE), exist_ok=True)
    with open(PREFS_FILE, "w", encoding="utf-8") as f:
        json.dump(prefs, f, indent=2)

@app.get("/health")
def health_check():
    return {"status": "ok"}

@app.get("/api/preferences")
def get_preferences():
    return load_preferences()

@app.post("/api/preferences")
def update_preferences(prefs: PreferencesSchema):
    save_preferences(prefs.dict())
    return {"status": "success", "preferences": prefs}

@app.post("/api/generate-brief")
def generate_brief(prefs_override: Optional[PreferencesSchema] = None):
    if prefs_override:
        prefs = prefs_override.dict()
    else:
        prefs = load_preferences()
        
    language = prefs.get("language", "en")
    scope = prefs.get("scope", "world")
    state = prefs.get("state", "")
    district = prefs.get("district", "")
    
    news_key = prefs.get("newsapiKey") or os.getenv("NEWSAPI_KEY")
    gemini_key = prefs.get("geminiKey") or os.getenv("GEMINI_API_KEY")
    
    # 1. Fetch news articles
    articles = fetch_top_news(
        scope=scope,
        state=state,
        district=district,
        language=language,
        api_key=news_key
    )
    
    if not articles:
        raise HTTPException(status_code=404, detail="No articles found for the selected geographic criteria.")
        
    # Translate articles into the user's selected language
    from services.ai_summarizer import translate_articles
    articles = translate_articles(articles, target_language=language, api_key=gemini_key)
        
    # 2. Summarize news articles
    summary = summarize_news(
        articles,
        target_language=language,
        scope=scope,
        state=state,
        district=district,
        api_key=gemini_key
    )
    
    # Determine the status mode
    is_simulated = not (news_key and gemini_key)
    
    return {
        "summary": summary,
        "articles": articles,
        "mode": "Simulated Mode" if is_simulated else "Live AI Mode",
        "preferences": {
            "scope": scope,
            "state": state,
            "district": district,
            "language": language
        }
    }

@app.post("/api/article-detail")
def get_article_detail(payload: ArticleDetailPayload):
    prefs = load_preferences()
    gemini_key = prefs.get("geminiKey") or os.getenv("GEMINI_API_KEY")
    
    bullets = generate_deep_dive(
        article={"title": payload.title, "description": payload.description},
        target_language=payload.language or "en",
        api_key=gemini_key
    )
    
    return {
        "title": payload.title,
        "bullets": bullets
    }

# Serve Frontend static files
frontend_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "frontend"))

if os.path.exists(frontend_dir):
    @app.get("/")
    def read_index():
        return FileResponse(os.path.join(frontend_dir, "index.html"))
        
    app.mount("/", StaticFiles(directory=frontend_dir), name="frontend")
