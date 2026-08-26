from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from apscheduler.schedulers.background import BackgroundScheduler
from datetime import datetime

# ----------------- FastAPI setup -----------------
app = FastAPI()

# CORS: allow your PWA to fetch data
origins = [
    "http://127.0.0.1:5500",  # Live Server (optional)
    "http://localhost:5500"
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ----------------- Global variable -----------------
news_data = [
    {"title":"Weekly Update 1","date":"2025-11-29","content":"Initial news item."}
]

# ----------------- API endpoint -----------------
@app.get("/news")
def get_news():
    return news_data

# ----------------- Placeholder scraper -----------------
def fetch_news_from_site():
    """
    Replace this function with your real scraper.
    Currently returns mock weekly news.
    """
    print("Fetching news from site...")
    return [
        {"title":"Weekly Update 1","date":"2025-11-29","content":"This is the first weekly news item."},
        {"title":"Weekly Update 2","date":"2025-11-22","content":"This is the second weekly news item."},
        {"title":"Weekly Update 3","date":"2025-11-15","content":"Third weekly news update."}
    ]

# ----------------- Weekly update function -----------------
def update_news():
    global news_data
    print(f"[{datetime.now()}] Updating news...")
    news_data = fetch_news_from_site()

# ----------------- Scheduler -----------------
scheduler = BackgroundScheduler()
scheduler.add_job(update_news, 'interval', weeks=1)  # runs every week
scheduler.start()

# ----------------- Serve PWA -----------------
app.mount("/", StaticFiles(directory="D:\hackjack\mobile_app", html=True), name="static")
