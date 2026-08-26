from dotenv import load_dotenv
import os

load_dotenv()

SQLALCHEMY_URL = os.getenv("SQLALCHEMY_URL", "sqlite:///./weekly_news.db")
INGEST_API_KEY = os.getenv("INGEST_API_KEY", "changeme")
LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")
