import logging
from config import LOG_LEVEL

fmt = "%(asctime)s [%(levelname)s] %(name)s: %(message)s"
logging.basicConfig(level=LOG_LEVEL, format=fmt)
logger = logging.getLogger("weekly_scraper")
