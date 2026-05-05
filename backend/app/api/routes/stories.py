from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from uuid import UUID
from app.db.session import get_db
from app.models import Story, StoryArticle
from app.schemas import StoryResponse, StoryDetailResponse
from app.core.security import get_current_user
from app.core.logging import logger

router = APIRouter()


@router.get("")
async def list_stories(
    skip: int = Query(0),
    limit: int = Query(20),
    category: str = Query(None),
    confidence_min: float = Query(None),
    db: Session = Depends(get_db)
):
    """List stories with optional filtering"""
    query = db.query(Story)
    
    if category:
        query = query.filter(Story.category == category)
    
    if confidence_min is not None:
        query = query.filter(Story.confidence_score >= confidence_min)
    
    # Order by most recent first
    query = query.order_by(Story.last_updated_at.desc())
    
    total = query.count()
    stories = query.offset(skip).limit(limit).all()
    
    return {
        "items": [StoryResponse.from_orm(s) for s in stories],
        "total": total,
        "skip": skip,
        "limit": limit,
    }


@router.get("/{story_id}")
async def get_story(story_id: UUID, db: Session = Depends(get_db)):
    """Get detailed story view"""
    story = db.query(Story).filter(Story.id == story_id).first()
    if not story:
        raise HTTPException(status_code=404, detail="Story not found")
    
    return StoryDetailResponse.from_orm(story)


@router.get("/{story_id}/sources")
async def get_story_sources(story_id: UUID, db: Session = Depends(get_db)):
    """Get sources for a story"""
    story_articles = db.query(StoryArticle).filter(
        StoryArticle.story_id == story_id
    ).all()
    
    sources = []
    for sa in story_articles:
        article = sa.article
        sources.append({
            "source_id": str(article.source_id),
            "source_name": article.source.name,
            "article_id": str(article.id),
            "title": article.title,
            "url": article.url,
            "published_at": article.published_at,
            "similarity_score": sa.similarity_score,
        })
    
    return {"story_id": str(story_id), "sources": sources}


@router.post("/{story_id}/approve-summary")
async def approve_summary(
    story_id: UUID,
    current_user: dict = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Admin: approve summary for publication"""
    if not current_user.get("is_admin"):
        raise HTTPException(status_code=403, detail="Forbidden")
    
    story = db.query(Story).filter(Story.id == story_id).first()
    if not story:
        raise HTTPException(status_code=404, detail="Story not found")
    
    story.status = "approved"
    db.commit()
    
    logger.info(f"Approved summary for story {story_id}")
    return {"status": "approved", "story_id": str(story_id)}


@router.post("/{story_id}/flag-sensitive")
async def flag_sensitive(
    story_id: UUID,
    reason: str = Query(...),
    current_user: dict = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Admin: flag story as sensitive"""
    if not current_user.get("is_admin"):
        raise HTTPException(status_code=403, detail="Forbidden")
    
    story = db.query(Story).filter(Story.id == story_id).first()
    if not story:
        raise HTTPException(status_code=404, detail="Story not found")
    
    story.status = "sensitive"
    db.commit()
    
    logger.info(f"Flagged story {story_id} as sensitive: {reason}")
    return {"status": "flagged", "story_id": str(story_id)}
