import requests
from bs4 import BeautifulSoup
from datetime import datetime
import os
import logging
import sqlite3

# ================= CONFIG =================
BASE_URL = "https://www.novinky.cz/"  # change to your website
DB_PATH = os.getenv("DB_PATH", "weekly_news.db")
LOG_FILE = os.getenv("LOG_FILE", "scraper.log")
# ==========================================

# ===== Logging setup =====
logger = logging.getLogger("weekly_scraper")
logger.setLevel(logging.INFO)
formatter = logging.Formatter("[%(asctime)s] %(levelname)s - %(message)s")

# Log to file
fh = logging.FileHandler(LOG_FILE)
fh.setFormatter(formatter)
logger.addHandler(fh)

# Log to console
ch = logging.StreamHandler()
ch.setFormatter(formatter)
logger.addHandler(ch)


# ===== Database setup =====
def init_db():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS news (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            url TEXT NOT NULL UNIQUE,
            date TEXT,
            content TEXT
        )
    """)
    conn.commit()
    return conn


def insert_if_new(conn, title, url, date, content):
    cursor = conn.cursor()
    try:
        cursor.execute(
            "INSERT INTO news (title, url, date, content) VALUES (?, ?, ?, ?)",
            (title, url, date, content)
        )
        conn.commit()
        logger.info(f"Added: {title}")
        return True
    except sqlite3.IntegrityError:
        logger.info(f"Already exists: {title}")
        return False


# ===== Utils =====
def clean_text(text):
    return " ".join(text.split()).strip()


def canonicalize_url(base, link):
    from urllib.parse import urljoin
    return urljoin(base, link)


# ===== Scraper =====
def scrape_news():
    logger.info("Starting scraper...")

    conn = init_db()
    try:
        response = requests.get(BASE_URL, timeout=15)
        response.raise_for_status()
    except Exception as e:
        logger.error(f"Failed to fetch {BASE_URL}: {e}")
        return

    soup = BeautifulSoup(response.text, "html.parser")
    articles = soup.select(".article")  # adjust selector

    new_count = 0
    for article in articles:
        try:
            title_el = article.select_one(".title")
            link_el = article.select_one("a")
            date_el = article.select_one(".date")
            content_el = article.select_one(".content")

            title = clean_text(title_el.get_text()) if title_el else None
            url = canonicalize_url(BASE_URL, link_el["href"]) if link_el else None
            date = clean_text(date_el.get_text()) if date_el else None
            content = clean_text(content_el.get_text()) if content_el else None

            if not title or not url:
                continue

            inserted = insert_if_new(conn, title, url, date, content)
            if inserted:
                new_count += 1

        except Exception as e:
            logger.error(f"Error parsing article: {e}")

    logger.info(f"Scraping finished. New articles added: {new_count}")
    conn.close()


if __name__ == "__main__":
    scrape_news()
