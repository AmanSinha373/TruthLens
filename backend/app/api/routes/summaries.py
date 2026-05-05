from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from uuid import UUID
from app.db.session import get_db
from app.models import Story
from app.schemas import StorySummaryResponse

router = APIRouter()


@router.get("/{story_id}/summary")
async def get_summary(story_id: UUID, db: Session = Depends(get_db)):
    """Get summary for a story"""
    story = db.query(Story).filter(Story.id == story_id).first()
    if not story:
        raise HTTPException(status_code=404, detail="Story not found")
    
    if not story.summaries:
        raise HTTPException(status_code=404, detail="No summary available")
    
    # Return latest summary
    latest_summary = story.summaries[-1]
    return StorySummaryResponse.from_orm(latest_summary)
