from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from uuid import UUID
from typing import List
from app.db.session import get_db
from app.models import Source
from app.schemas import SourceResponse, SourceCreate, SourceUpdate
from app.core.security import get_current_user
from app.core.logging import logger

router = APIRouter()


@router.get("")
async def list_sources(
    enabled_only: bool = Query(False),
    db: Session = Depends(get_db)
):
    """List all sources"""
    query = db.query(Source)
    
    if enabled_only:
        query = query.filter(Source.enabled == True)
    
    sources = query.all()
    return [SourceResponse.from_orm(s) for s in sources]


@router.get("/{source_id}")
async def get_source(source_id: UUID, db: Session = Depends(get_db)):
    """Get a specific source"""
    source = db.query(Source).filter(Source.id == source_id).first()
    if not source:
        raise HTTPException(status_code=404, detail="Source not found")
    
    return SourceResponse.from_orm(source)


@router.post("")
async def create_source(
    source: SourceCreate,
    current_user: dict = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Create a new source (admin only)"""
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


@router.patch("/{source_id}")
async def update_source(
    source_id: UUID,
    source_update: SourceUpdate,
    current_user: dict = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Update a source (admin only)"""
    if not current_user.get("is_admin"):
        raise HTTPException(status_code=403, detail="Forbidden")
    
    source = db.query(Source).filter(Source.id == source_id).first()
    if not source:
        raise HTTPException(status_code=404, detail="Source not found")
    
    update_data = source_update.dict(exclude_unset=True)
    for field, value in update_data.items():
        setattr(source, field, value)
    
    db.commit()
    db.refresh(source)
    
    logger.info(f"Updated source: {source.name}")
    return SourceResponse.from_orm(source)


@router.post("/{source_id}/enable")
async def enable_source(
    source_id: UUID,
    current_user: dict = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Enable a source"""
    if not current_user.get("is_admin"):
        raise HTTPException(status_code=403, detail="Forbidden")
    
    source = db.query(Source).filter(Source.id == source_id).first()
    if not source:
        raise HTTPException(status_code=404, detail="Source not found")
    
    source.enabled = True
    db.commit()
    
    return {"status": "enabled", "source_id": str(source_id)}


@router.post("/{source_id}/disable")
async def disable_source(
    source_id: UUID,
    current_user: dict = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Disable a source"""
    if not current_user.get("is_admin"):
        raise HTTPException(status_code=403, detail="Forbidden")
    
    source = db.query(Source).filter(Source.id == source_id).first()
    if not source:
        raise HTTPException(status_code=404, detail="Source not found")
    
    source.enabled = False
    db.commit()
    
    return {"status": "disabled", "source_id": str(source_id)}
