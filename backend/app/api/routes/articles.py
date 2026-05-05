from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from uuid import UUID
from app.db.session import get_db
from app.models import Article
from app.schemas import ArticleResponse

router = APIRouter()


@router.get("")
async def list_articles(
    skip: int = Query(0),
    limit: int = Query(20),
    db: Session = Depends(get_db)
):
    """List articles with pagination"""
    articles = db.query(Article).offset(skip).limit(limit).all()
    total = db.query(Article).count()
    
    return {
        "items": [ArticleResponse.from_orm(a) for a in articles],
        "total": total,
        "skip": skip,
        "limit": limit,
    }


@router.get("/{article_id}")
async def get_article(article_id: UUID, db: Session = Depends(get_db)):
    """Get a specific article"""
    article = db.query(Article).filter(Article.id == article_id).first()
    if not article:
        raise HTTPException(status_code=404, detail="Article not found")
    
    return ArticleResponse.from_orm(article)
