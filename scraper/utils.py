from hashlib import sha256
from dateutil import parser as dateparser
import re
from bs4 import BeautifulSoup


def canonicalize_url(link: str, base: str = "") -> str:
    return link.strip() if link else None


def compute_hash(title: str, url: str) -> str:
    h = sha256()
    h.update((title or "").encode("utf-8"))
    h.update((url or "").encode("utf-8"))
    return h.hexdigest()


def parse_date(text: str):
    try:
        return dateparser.parse(text)
    except Exception:
        return None


def clean_html(html: str) -> str:
    soup = BeautifulSoup(html, "html.parser")
    for s in soup(["script", "style"]):
        s.decompose()
    text = soup.get_text(separator=" ", strip=True)
    text = re.sub(r"\s+", " ", text)
    return text
