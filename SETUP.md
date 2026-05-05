# TruthLens AI - Initial Setup Guide

## Pre-Launch Checklist

- [ ] Docker and Docker Compose installed
- [ ] At least 8GB RAM available
- [ ] 20GB disk space available
- [ ] Port 3000, 5432, 6379, 6333, 8000, 11434 not in use

## Launch Steps

### 1. Clone and Setup

```bash
git clone <repo>
cd TruthLens
chmod +x bootstrap.sh
./bootstrap.sh
```

### 2. First Time Setup

Wait for all services to be healthy:
```bash
docker-compose ps
# All services should show "healthy" in STATUS column
```

### 3. Add Admin User

```bash
# Connect to backend
docker exec -it truthlens-backend bash

# Create admin user (you'll be prompted for password)
python -c "
from app.db.session import SessionLocal, engine
from app.models import User
from app.core.security import get_password_hash
import uuid

Base.metadata.create_all(bind=engine)
db = SessionLocal()

admin = User(
    id=uuid.uuid4(),
    username='admin',
    email='admin@truthlens.local',
    hashed_password=get_password_hash('changeme123'),
    is_admin=True,
    is_active=True,
)
db.add(admin)
db.commit()
print('Admin user created successfully')
"
```

### 4. Add Initial News Sources

Use the Admin Panel to add sources:
1. Go to http://localhost:3000/admin
2. Login with `admin` / `changeme123`
3. Go to "Sources" section
4. Add RSS feed URLs:

**Example Indian News Sources:**
- https://indianexpress.com/feed/
- https://feeds.thehindu.com/thehindu
- https://feeds.ndtv.com/ndtv/india
- https://hindustantimes.feedsportal.com/c/34254/f/534975/index.rss

### 5. Trigger First Ingestion

1. In Admin Panel, click "Trigger Ingestion"
2. Wait 2-5 minutes for RSS feeds to be fetched
3. Articles will be processed in background

### 6. Monitor Progress

```bash
# View backend logs
docker-compose logs -f backend

# View worker logs
docker-compose logs -f celery_worker

# Check Ollama model
curl http://localhost:11434/api/tags
```

## After Launch

### Create Your First Story

1. Go to home page (http://localhost:3000)
2. Browse the latest stories
3. Click a story to see:
   - Multi-source comparison
   - Confidence breakdown
   - AI debate discussion
   - Frame analysis

### Experiment with Admin Features

1. Go to Admin Dashboard
2. Try:
   - Updating source credibility baselines
   - Regenerating summaries
   - Regenerating debates in different languages
   - Flagging sensitive stories

## Troubleshooting

### Services not starting
```bash
# Check Docker
docker ps
docker-compose logs [service]

# Restart everything
docker-compose restart
```

### High memory usage
- Ollama needs 4-6GB RAM
- Reduce model size: use `mistral` or `neural-chat` instead of `llama2`

### Slow ingestion
- Initial embedding generation is slow
- This is normal for first run
- Check celery logs: `docker-compose logs -f celery_worker`

### Database errors
```bash
# Reset database (WARNING: Deletes all data)
docker-compose down
rm -rf postgres_data
docker-compose up -d postgres
```

## Next Steps

1. Configure additional RSS sources
2. Adjust clustering threshold in `.env`
3. Modify credibility baseline weights
4. Customize prompts for your use case
5. Add more Ollama models

## Documentation

- API Documentation: http://localhost:8000/docs
- Methodology: http://localhost:3000/methodology
- README: [See main README.md]

## Support

For issues or questions:
- Check logs: `docker-compose logs -f`
- See README.md
- Review configuration in `app/config.py`
