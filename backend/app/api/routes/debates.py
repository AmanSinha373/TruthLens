from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from uuid import UUID
from app.db.session import get_db
from app.models import Story
from app.schemas import StoryDebateResponse

router = APIRouter()


@router.get("/{story_id}/debate")
async def get_debate(
    story_id: UUID,
    language: str = Query("en", regex="^(en|hi_hinglish)$"),
    format_type: str = Query("text", regex="^(text|podcast)$"),
    db: Session = Depends(get_db)
):
    """Get debate for a story"""
    story = db.query(Story).filter(Story.id == story_id).first()
    if not story:
        raise HTTPException(status_code=404, detail="Story not found")
    
    # Find debate by language and format
    debate = None
    for d in story.debates:
        if d.language == language and d.format == format_type:
            debate = d
            break
    
    if not debate:
        raise HTTPException(status_code=404, detail="Debate not available for this language/format")
    
    return StoryDebateResponse.from_orm(debate)
