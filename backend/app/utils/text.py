import hashlib
import json
from datetime import datetime, timedelta
from typing import Optional
import secrets
import string


def generate_slug(text: str) -> str:
    """Generate URL-friendly slug from text"""
    slug = text.lower()
    slug = slug.replace(" ", "-")
    slug = "".join(c for c in slug if c.isalnum() or c == "-")
    return slug[:50]


def normalize_text(text: str) -> str:
    """Normalize text for comparison"""
    return text.lower().strip()


def compute_text_hash(text: str) -> str:
    """Compute SHA256 hash of text"""
    return hashlib.sha256(text.encode()).hexdigest()


def paginate(items: list, page: int = 1, page_size: int = 20) -> tuple[list, dict]:
    """Paginate a list of items"""
    total = len(items)
    pages = (total + page_size - 1) // page_size
    
    start = (page - 1) * page_size
    end = start + page_size
    
    paginated_items = items[start:end]
    
    pagination = {
        "page": page,
        "page_size": page_size,
        "total": total,
        "pages": pages,
        "has_next": page < pages,
        "has_prev": page > 1,
    }
    
    return paginated_items, pagination
