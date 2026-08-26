from sqlalchemy import (
    create_engine, Column, Integer, String, DateTime, Text, UniqueConstraint
)
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from datetime import datetime
from config import SQLALCHEMY_URL

Base = declarative_base()
engine = create_engine(
    SQLALCHEMY_URL,
    connect_args={"check_same_thread": False} if "sqlite" in SQLALCHEMY_URL else {}
)
SessionLocal = sessionmaker(bind=engine)


class NewsItem(Base):
    __tablename__ = "news_items"
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(500), nullable=False)
    excerpt = Column(Text)
    canonical_url = Column(String(1000), nullable=False)
    image_url = Column(String(1000))
    published_at = Column(DateTime)
    scraped_at = Column(DateTime, default=datetime.utcnow)

    __table_args__ = (
        UniqueConstraint("canonical_url", name="uq_canonical_url"),
    )


def init_db():
    Base.metadata.create_all(bind=engine)


def get_session():
    return SessionLocal()


def insert_if_new(session, item: dict):
    """
    Insert item if canonical_url is not already in DB.
    Returns (inserted: bool, obj)
    """
    existing = session.query(NewsItem).filter_by(
        canonical_url=item["canonical_url"]
    ).first()

    if existing:
        return False, existing

    obj = NewsItem(
        title=item.get("title"),
        excerpt=item.get("excerpt"),
        canonical_url=item.get("canonical_url"),
        image_url=item.get("image_url"),
        published_at=item.get("published_at"),
    )
    session.add(obj)
    session.commit()
    session.refresh(obj)
    return True, obj
