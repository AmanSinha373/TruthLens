# API Documentation - TruthLens AI

## Base URL
```
http://localhost:8000/api/v1
```

## Authentication

Protected endpoints require JWT token:
```
Authorization: Bearer <token>
```

### Get Token
```bash
POST /admin/login
Content-Type: application/json

{
  "username": "admin",
  "password": "password"
}

Response:
{
  "access_token": "eyJ0eXAiOiJKV1QiLCJhbGc...",
  "token_type": "bearer",
  "expires_in": 86400
}
```

## Endpoints

### Health Check
```bash
GET /health

Response:
{
  "status": "healthy",
  "components": {
    "llm": "healthy",
    "vector_store": "healthy",
    "embeddings": "healthy",
    "database": "healthy"
  }
}
```

### List Stories
```bash
GET /stories?skip=0&limit=20&category=politics&confidence_min=0.7

Parameters:
- skip (int): Pagination offset
- limit (int): Items per page
- category (string): Filter by category
- confidence_min (float): Minimum confidence score

Response:
{
  "items": [
    {
      "id": "uuid",
      "neutral_title": "...",
      "category": "politics",
      "confidence_level": "High",
      "confidence_score": 0.85,
      "source_count": 3,
      "summaries": [...],
      "debates": [...]
    }
  ],
  "total": 42,
  "skip": 0,
  "limit": 20
}
```

### Get Story Details
```bash
GET /stories/{story_id}

Response:
{
  "id": "uuid",
  "neutral_title": "...",
  "status": "active",
  "confidence_level": "High",
  "confidence_score": 0.85,
  "source_count": 3,
  "story_articles": [
    {
      "article_id": "uuid",
      "similarity_score": 0.92,
      "article": {
        "id": "uuid",
        "title": "...",
        "url": "...",
        "source": {...}
      }
    }
  ],
  "summaries": [
    {
      "neutral_headline": "...",
      "short_summary": "...",
      "common_facts": [...],
      "disputed_claims": [...]
    }
  ]
}
```

### Get Story Summary
```bash
GET /stories/{story_id}/summary

Response:
{
  "neutral_headline": "...",
  "short_summary": "...",
  "bullet_summary": ["...", "..."],
  "common_facts": ["..."],
  "disputed_claims": ["..."],
  "missing_context": ["..."],
  "uncertainty_note": "...",
  "citations": [...]
}
```

### Get Debate
```bash
GET /stories/{story_id}/debate?language=en&format=text

Parameters:
- language: "en" | "hi_hinglish"
- format: "text" | "podcast"

Response:
{
  "speakers": [
    {
      "speaker": "Dr. X",
      "text": "..."
    },
    {
      "speaker": "Er. Ambi",
      "text": "..."
    },
    {
      "speaker": "Mr. Jojo",
      "text": "..."
    }
  ]
}
```

### List Articles
```bash
GET /articles?skip=0&limit=20

Response:
{
  "items": [
    {
      "id": "uuid",
      "title": "...",
      "url": "...",
      "source_id": "uuid",
      "published_at": "2024-01-01T00:00:00",
      "embedding_status": "completed",
      "cluster_status": "completed"
    }
  ],
  "total": 1024,
  "skip": 0,
  "limit": 20
}
```

### List Sources
```bash
GET /sources?enabled_only=false

Response:
[
  {
    "id": "uuid",
    "name": "Indian Express",
    "rss_url": "https://...",
    "enabled": true,
    "credibility_baseline": 0.75,
    "language": "en",
    "category": "news"
  }
]
```

## Admin Endpoints

All admin endpoints require authentication.

### Create Source
```bash
POST /admin/sources
Authorization: Bearer <token>
Content-Type: application/json

{
  "name": "Source Name",
  "rss_url": "https://example.com/feed.xml",
  "base_url": "https://example.com",
  "language": "en",
  "country": "India",
  "credibility_baseline": 0.7
}

Response:
{
  "id": "uuid",
  "name": "Source Name",
  ...
}
```

### Trigger Ingestion
```bash
POST /admin/ingestion/run
Authorization: Bearer <token>

Response:
{
  "status": "ingestion_queued",
  "sources_count": 5
}
```

### Get Ingestion Jobs
```bash
GET /admin/ingestion/jobs
Authorization: Bearer <token>

Response:
{
  "jobs": [
    {
      "id": "uuid",
      "job_type": "ingestion",
      "status": "completed",
      "started_at": "...",
      "completed_at": "..."
    }
  ]
}
```

### Regenerate Summary
```bash
POST /admin/stories/{story_id}/regenerate-summary
Authorization: Bearer <token>

Response:
{
  "status": "regeneration_queued",
  "story_id": "uuid"
}
```

### Regenerate Debate
```bash
POST /admin/stories/{story_id}/regenerate-debate
Authorization: Bearer <token>

Response:
{
  "status": "regeneration_queued",
  "story_id": "uuid"
}
```

### Approve Summary
```bash
POST /admin/stories/{story_id}/approve-summary
Authorization: Bearer <token>

Response:
{
  "status": "approved",
  "story_id": "uuid"
}
```

### Flag as Sensitive
```bash
POST /admin/stories/{story_id}/flag-sensitive?reason=...
Authorization: Bearer <token>

Response:
{
  "status": "flagged",
  "story_id": "uuid"
}
```

## Error Responses

All errors return standard format:

```json
{
  "detail": "Error message explaining what went wrong"
}
```

Common HTTP Status Codes:
- `200`: Success
- `201`: Created
- `400`: Bad Request
- `401`: Unauthorized (authentication required)
- `403`: Forbidden (insufficient permissions)
- `404`: Not Found
- `422`: Validation Error
- `500`: Server Error

## Rate Limiting

No rate limiting for MVP, but recommended for production:
- Admin endpoints: 100 requests/hour
- Public endpoints: 1000 requests/hour

## Webhooks

Future feature - currently not available.

## Pagination

All list endpoints support pagination:
- `skip`: Number of items to skip (default: 0)
- `limit`: Number of items to return (default: 20, max: 100)

```bash
# Get next page
GET /stories?skip=20&limit=20
```

## Filtering

### By Confidence
```bash
GET /stories?confidence_min=0.7
GET /stories?confidence_min=0.5&confidence_max=0.7
```

### By Category
```bash
GET /stories?category=politics
```

### By Date
```bash
GET /articles?published_after=2024-01-01&published_before=2024-01-31
```
