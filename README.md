# TruthLens AI - Local-First News Intelligence Platform

## Overview

TruthLens AI is a free, open-source platform that:
- Ingests news from RSS feeds of Indian news organizations
- Clusters similar articles into coherent stories
- Compares how different sources report the same event
- Generates neutral, source-backed summaries
- Provides transparent confidence scoring
- Creates AI-generated debate discussions in English and Hindi/Hinglish

## Important Note on Truth and Bias

**This system does NOT determine absolute truth.** It provides:
- `confidence estimates` based on visible signals
- `source credibility assessments` based on configuration
- `evidence scoring` based on article characteristics
- `cross-source agreement analysis`
- `framing analysis` to highlight potential bias indicators

It explicitly avoids:
- Truth claims
- Political judgments
- Targeting individuals or groups
- Bias labels without evidence

## Quick Start

### Prerequisites
- Docker and Docker Compose
- At least 8GB RAM (12GB recommended for Ollama)
- 20GB free disk space

### Installation

```bash
git clone <repository>
cd TruthLens
docker-compose up -d
```

Wait for all services to be healthy (check with `docker-compose ps`), then:

1. **Generate Ollama models:**
```bash
docker exec truthlens-ollama ollama pull llama2
# Or other models: mistral, qwen2.5
```

2. **Access the application:**
- Frontend: http://localhost:3000
- Backend API: http://localhost:8000
- API Docs: http://localhost:8000/docs
- Admin Panel: http://localhost:3000/admin

3. **First Login:**
   - Default admin credentials need to be set up through database
   - See db/seed_admin.py

### Architecture

```
TruthLens/
├── backend/              # FastAPI Python backend
│   ├── app/
│   │   ├── api/         # API routes
│   │   ├── models/      # SQLAlchemy models
│   │   ├── schemas/     # Pydantic schemas
│   │   ├── services/    # Business logic
│   │   ├── workers/     # Celery tasks
│   │   └── utils/       # Utilities
│   └── requirements.txt
├── frontend/            # Next.js React frontend
│   ├── app/            # Next.js pages
│   ├── components/     # React components
│   └── package.json
└── docker-compose.yml
```

### Services

| Service | Port | Purpose |
|---------|------|---------|
| Frontend (Next.js) | 3000 | User interface |
| Backend (FastAPI) | 8000 | API endpoints |
| PostgreSQL | 5432 | Main database |
| Redis | 6379 | Caching & queue |
| Qdrant | 6333 | Vector database |
| Ollama | 11434 | Local LLM |

### Core Services

#### Ingestion Pipeline
- **RSS Ingestion:** Fetches feeds from curated sources
- **Content Extraction:** Safely extracts article text
- **Deduplication:** Prevents duplicate articles

#### Processing Pipeline
1. **Embeddings:** Uses sentence-transformers locally
2. **Clustering:** Groups similar articles into stories
3. **Credibility Scoring:** Evaluates evidence quality
4. **Framing Analysis:** Detects bias indicators

#### Generation Pipeline
1. **Summarization:** Creates neutral summaries via Ollama
2. **Debate Generation:** Creates multi-perspective discussions
3. **Confidence Estimates:** Provides explainable scores

## Configuration

### Environment Variables

Create a `.env` file in the backend directory:

```
OLLAMA_MODEL=llama2
JWT_SECRET=your-secret-key-change-in-production
STORY_CLUSTER_THRESHOLD=0.78
```

### Adding News Sources

From the Admin Dashboard:
1. Go to Sources Management
2. Add RSS feed URL
3. Set credibility baseline (0.0 to 1.0)
4. Enable source

### Default Sources (Example)

Configured sources can include:
- Indian Express
- The Hindu
- NDTV
- Hindustan Times
- The Times of India
- BBC News India
- Reuters India
- etc.

## API Endpoints

### Public Endpoints
- `GET /health` - System health
- `GET /sources` - List active sources
- `GET /articles` - List articles with pagination
- `GET /articles/{id}` - Article details
- `GET /stories` - List stories
- `GET /stories/{id}` - Story details with all analysis
- `GET /stories/{id}/summary` - Story summary
- `GET /stories/{id}/debate?language=en&format=text` - Debate discussion

### Admin Endpoints (JWT Required)
- `POST /admin/login` - Get authentication token
- `POST /admin/sources` - Create new source
- `PATCH /admin/sources/{id}` - Update source
- `POST /admin/ingestion/run` - Trigger ingestion
- `POST /admin/stories/{id}/regenerate-summary` - Regenerate summary
- `POST /admin/stories/{id}/approve-summary` - Approve for publication

## Data Models

### Core Entities
- **Source:** News organization/publication
- **Article:** Individual news article
- **Story:** Clustered collection of related articles
- **StorySummary:** AI-generated summary with analysis
- **StoryDebate:** Multi-perspective discussion
- **CredibilityScore:** Evidence-based confidence metrics

## Credibility Scoring Explained

### Components (Weighted)
1. **Source Credibility (25%):** Publisher baseline
2. **Article Evidence (25%):** Factual indicators
3. **Cross-Source Agreement (35%):** Corroboration
4. **Framing Risk (15%):** Bias indicators

### Signals Analyzed
- **Positive:** Author credit, publication date, quotes, links, diversity
- **Negative:** Loaded language, one-sidedness, anonymous sourcing, sensationalism, excessive caps

### Labels
- **High:** 78%+ confidence
- **Medium:** 50-77%
- **Low:** <50%

## Safety and Ethics

### Content Policies
No platform content should:
- Doxx or target individuals
- Include hacked/private documents  
- Bypass authentication or paywalls
- Promote violence or hate speech
- Make unfounded criminal allegations
- Target protected groups

### Sensitive Story Handling
Stories automatically flagged for review if they involve:
- Criminal allegations
- Communal/religious angles
- Political corruption claims
- Minors
- Ongoing investigations

Admin must explicitly approve publication of sensitive content.

## Limitations

1. **No Absolute Truth:** Confidence scores indicate support level, not truth
2. **Limited Scope:** Indian news sources only in this MVP
3. **Language-Specific:** English and Hinglish/Hindi support
4. **Model Limitations:** Local Ollama models have inherent limitations
5. **Recency:** Only recent articles from active feeds

## Extending the Platform

### Adding New LLM Providers

Implement the `LLMProvider` interface in `app/services/llm/base.py`:

```python
class MyLLMProvider(LLMProvider):
    async def generate(self, prompt, schema=None):
        # Your implementation
        pass
        
    async def health_check(self):
        # Check service availability
        pass
```

### Adding New Data Sources

1. Create source adapter if needed
2. Add RSS feed through admin panel
3. System automatically ingests on schedule

### Custom Scoring Signals

Extend `DeterministicCredibilityScorer` in `app/services/credibility/deterministic_scorer.py`

## Development

### Running Tests
```bash
# Backend tests
docker exec truthlens-backend pytest

# Frontend tests
cd frontend && npm test
```

### Building
```bash
docker-compose build
```

### Logs
```bash
docker-compose logs -f backend
docker-compose logs -f frontend
docker-compose logs -f celery_worker
```

## Contributing

This is an open-source project. Contributions welcome!

Areas of interest:
- Additional news source support
- Improved embeddings/clustering
- Better framing analysis
- Multi-language support
- Frontend enhancements
- Additional safety checks

## License

[Specify appropriate open-source license]

##  Disclaimer

TruthLens AI is a research and educational tool. It is not a substitute for professional journalism, fact-checking, or legal analysis. 

No claim is made to determine objective truth. All confidence scores are estimates based on transparent but fallible metrics.

## Support

Issues and questions: [Project GitHub/Forum]

## Acknowledgments

- Built with FastAPI, Next.js, PostgreSQL, Qdrant, Ollama
- Embeddings by sentence-transformers
- Free and open-source software
