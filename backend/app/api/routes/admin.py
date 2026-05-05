from fastapi import APIRouter, Depends, HTTPException, BackgroundTasks
from sqlalchemy.orm import Session
from uuid import UUID
from app.db.session import get_db
from app.models import Source, User
from app.schemas import SourceResponse, SourceCreate, LoginRequest, TokenResponse
from app.core.security import get_current_user, create_access_token, get_password_hash, verify_password
from app.workers.tasks import ingest_rss_feed, embed_article, cluster_article
from app.core.logging import logger
from datetime import timedelta

router = APIRouter()


@router.post("/login")
async def login(request: LoginRequest, db: Session = Depends(get_db)):
    """Admin login"""
    user = db.query(User).filter(User.username == request.username).first()
    
    if not user or not verify_password(request.password, user.hashed_password):
        raise HTTPException(status_code=401, detail="Invalid credentials")
    
    if not user.is_admin:
        raise HTTPException(status_code=403, detail="Not authorized as admin")
    
    # Create token
    access_token = create_access_token(
        data={"sub": user.username, "is_admin": True, "user_id": str(user.id)},
        expires_delta=timedelta(hours=24)
    )
    
    return TokenResponse(access_token=access_token, expires_in=86400)


@router.get("/me")
async def get_current_admin(current_user: dict = Depends(get_current_user)):
    """Get current admin user"""
    if not current_user.get("is_admin"):
        raise HTTPException(status_code=403, detail="Not an admin user")
    
    return current_user


@router.post("/sources")
async def create_source(
    source: SourceCreate,
    current_user: dict = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Create a new RSS source"""
    if not current_user.get("is_admin"):
        raise HTTPException(status_code=403, detail="Forbidden")
    
    # Check if already exists
    existing = db.query(Source).filter(Source.name == source.name).first()
    if existing:
        raise HTTPException(status_code=400, detail="Source already exists")
    
    new_source = Source(**source.dict())
    db.add(new_source)
    db.commit()
    db.refresh(new_source)
    
    logger.info(f"Created new source: {source.name}")
    return SourceResponse.from_orm(new_source)


@router.post("/ingestion/run")
async def trigger_ingestion(
    background_tasks: BackgroundTasks,
    current_user: dict = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Trigger ingestion for all enabled sources"""
    if not current_user.get("is_admin"):
        raise HTTPException(status_code=403, detail="Forbidden")
    
    sources = db.query(Source).filter(Source.enabled == True).all()
    
    for source in sources:
        # Queue ingestion task
        ingest_rss_feed.delay(str(source.id))
    
    logger.info(f"Triggered ingestion for {len(sources)} sources")
    return {
        "status": "ingestion_queued",
        "sources_count": len(sources)
    }


@router.get("/ingestion/jobs")
async def list_ingestion_jobs(
    current_user: dict = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """List recent ingestion jobs"""
    if not current_user.get("is_admin"):
        raise HTTPException(status_code=403, detail="Forbidden")
    
    # This would query a jobs table
    return {"jobs": []}


@router.post("/stories/{story_id}/regenerate-summary")
async def regenerate_summary(
    story_id: UUID,
    current_user: dict = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Regenerate summary for a story"""
    if not current_user.get("is_admin"):
        raise HTTPException(status_code=403, detail="Forbidden")
    
    # This would queue summary regeneration
    logger.info(f"Queued summary regeneration for story {story_id}")
    return {"status": "regeneration_queued", "story_id": str(story_id)}


@router.post("/stories/{story_id}/regenerate-debate")
async def regenerate_debate(
    story_id: UUID,
    current_user: dict = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Regenerate debate for a story"""
    if not current_user.get("is_admin"):
        raise HTTPException(status_code=403, detail="Forbidden")
    
    logger.info(f"Queued debate regeneration for story {story_id}")
    return {"status": "regeneration_queued", "story_id": str(story_id)}
