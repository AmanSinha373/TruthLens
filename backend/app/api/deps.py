from fastapi import Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.core.security import get_current_user as verify_jwt


async def get_current_admin(
    current_user: dict = Depends(verify_jwt),
    db: Session = Depends(get_db)
) -> dict:
    """Verify current user is admin"""
    if not current_user.get("is_admin"):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Admin access required"
        )
    return current_user
