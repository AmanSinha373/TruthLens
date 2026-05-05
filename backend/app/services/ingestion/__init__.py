import hashlib
from typing import Optional
from datetime import datetime
from sqlalchemy.orm import Session
from uuid import UUID
from app.models import Article
from app.core.logging import logger


def compute_article_hash(title: str, url: str) -> str:
    """Compute hash for article deduplication"""
    content = f"{title}{url}".encode("utf-8")
    return hashlib.sha256(content).hexdigest()


def article_exists(db: Session, content_hash: str, source_id: UUID) -> bool:
    """Check if article already exists"""
    existing = db.query(Article).filter(
        Article.content_hash == content_hash,
        Article.source_id == source_id
    ).first()
    return existing is not None


def get_or_create_article(
    db: Session,
    source_id: UUID,
    title: str,
    url: str,
    canonical_url: Optional[str] = None,
    author: Optional[str] = None,
    published_at: Optional[datetime] = None,
    raw_summary: Optional[str] = None,
    content_text: Optional[str] = None,
    language: str = "en",
    category: Optional[str] = None,
    region: Optional[str] = None,
) -> Article:
    """Get existing article or create new one"""
    
    content_hash = compute_article_hash(title, url)
    
    # Check if exists
    existing = db.query(Article).filter(
        Article.content_hash == content_hash
    ).first()
    
    if existing:
        logger.info(f"Article already exists: {title[:50]}")
        return existing
    
    # Create new
    article = Article(
        source_id=source_id,
        title=title,
        url=url,
        canonical_url=canonical_url or url,
        author=author,
        published_at=published_at,
        raw_summary=raw_summary,
        content_text=content_text,
        content_hash=content_hash,
        language=language,
        category=category,
        region=region,
        embedding_status="pending",
        cluster_status="pending",
    )
    
    db.add(article)
    db.commit()
    db.refresh(article)
    
    logger.info(f"Created new article: {title[:50]}")
    return article
