"""
Seed initial data for development
"""

import uuid
from datetime import datetime
from sqlalchemy.orm import Session
from app.db.session import SessionLocal, engine
from app.models import Base, Source, User
from app.core.security import get_password_hash


def seed_database():
    """Seed initial data"""
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    
    # Create admin user
    admin_exists = db.query(User).filter(User.username == "admin").first()
    if not admin_exists:
        admin = User(
            id=uuid.uuid4(),
            username="admin",
            email="admin@truthlens.local",
            hashed_password=get_password_hash("changeme123"),
            is_admin=True,
            is_active=True,
        )
        db.add(admin)
        print("✓ Created admin user (username: admin, password: changeme123)")
    
    # Add initial sources
    initial_sources = [
        {
            "name": "Indian Express",
            "rss_url": "https://indianexpress.com/feed/",
            "base_url": "https://indianexpress.com",
            "language": "en",
            "category": "news",
            "credibility_baseline": 0.8,
        },
        {
            "name": "The Hindu",
            "rss_url": "https://feeds.thehindu.com/thehindu",
            "base_url": "https://www.thehindu.com",
            "language": "en",
            "category": "news",
            "credibility_baseline": 0.80,
        },
        {
            "name": "NDTV",
            "rss_url": "https://feeds.ndtv.com/ndtv/india",
            "base_url": "https://www.ndtv.com",
            "language": "en",
            "category": "news",
            "credibility_baseline": 0.75,
        },
        {
            "name": "Hindustan Times",
            "rss_url": "https://hindustantimes.feedsportal.com/c/34254/f/534975/index.rss",
            "base_url": "https://www.hindustantimes.com",
            "language": "en",
            "category": "news",
            "credibility_baseline": 0.75,
        },
        {
            "name": "BBC News India",
            "rss_url": "http://feeds.bbc.co.uk/news/world/asia_india/rss.xml",
            "base_url": "https://www.bbc.com/news",
            "language": "en",
            "country": "India",
            "category": "news",
            "credibility_baseline": 0.85,
        },
    ]
    
    for source_data in initial_sources:
        exists = db.query(Source).filter(Source.name == source_data["name"]).first()
        if not exists:
            source = Source(
                id=uuid.uuid4(),
                **source_data
            )
            db.add(source)
            print(f"✓ Added source: {source_data['name']}")
    
    db.commit()
    db.close()
    print("\n✅ Database seeded successfully!")


if __name__ == "__main__":
    seed_database()
