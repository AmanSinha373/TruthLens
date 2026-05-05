# TruthLens AI - Getting Started

## What is TruthLens AI?

TruthLens AI is a **local-first, open-source platform** that helps you understand news by:

1. **Ingesting** news from multiple sources (RSS feeds)
2. **Clustering** similar stories together
3. **Comparing** how different sources report the same event
4. **Analyzing** evidence quality and framing
5. **Summarizing** neutrally with source attribution
6. **Generating** AI-powered debate discussions

## Important: What This IS and IS NOT

### This IS:
- ✅ Multi-source news comparison tool
- ✅ Evidence-backed analysis platform  
- ✅ Transparent confidence scoring system
- ✅ Framing and bias indicator analyzer
- ✅ Research and educational tool

### This IS NOT:
- ❌ Truth determination system
- ❌ Fact-checker replacement
- ❌ Political judgment maker
- ❌ Replacement for reading original sources

## Quick Start (5 minutes)

### 1. Install Docker

Download and install Docker Desktop from https://www.docker.com/products/docker-desktop

### 2. Clone and Start

```bash
# Clone the repository
git clone <repository-url>
cd TruthLens

# Run setup script
chmod +x dev-setup.sh
./dev-setup.sh

# Or manually:
docker-compose up -d
docker exec truthlens-backend python seed_data.py
```

### 3. Open in Browser

- **Frontend:** http://localhost:3000
- **Admin:** http://localhost:3000/admin (admin / changeme123)
- **API Docs:** http://localhost:8000/docs

### 4. Add News Sources

1. Go to Admin Panel
2. Click "Sources"
3. Add RSS feeds (sample provided)
4. Click "Trigger Ingestion"

## Understanding the Interface

### Home Page
Shows the latest clustered stories. Each story shows:
- **Neutral headline** generated from all sources
- **Confidence level** (High/Medium/Low)
- **Confidence score** (e.g., 78%)
- **Number of sources** reporting
- **Last updated** time

### Story Detail Page
Click any story to see:

#### Summary Section
- **Common facts** - what all sources agree on
- **Disputed claims** - what sources disagree about
- **Missing context** - important details not mentioned
- **Uncertainty notes** - where we're uncertain

#### Sources Comparison
- **Headlines** from each source
- **Tone** (neutral, critical, supportive, etc.)
- **Evidence quality** assessment
- **Unique claims** from each source

#### Framing Analysis
- **Loaded terms** detected
- **One-sidedness** indicators
- **Emphasis differences** between sources
- **Credibility signals** identified

#### AI Debate Session
Three perspectives on the story:
- **Dr. X** - Policy/governance perspective
- **Er. Ambi** - Data/evidence perspective  
- **Mr. Jojo** - Common citizen perspective

Click language button to read in:
- 🇬🇧 English
- 🇮🇳 Hindi/Hinglish

### Admin Dashboard
Manage the platform:
- Add/disable sources
- Trigger manual ingestion
- Review pending stories
- Regenerate summaries
- Flag sensitive content
- View job status

## Confidence Scoring Explained

Our confidence scores are NOT truth scores. They estimate how well-supported reporting appears based on visible signals.

### Score Components (25% each + 15%):
1. **Source Credibility (25%)**
   - Admin-set baseline for each publisher
   - Based on track record and editorial standards

2. **Article Evidence (25%)**
   - Signals: author credit, publication date, quotes
   - Signals: links, sufficient length, data references
   - Reduced by: loaded language, vague sourcing

3. **Cross-Source Agreement (35%)**
   - Multiple sources reporting same event
   - Diversity of sources (ideological, geographic, type)
   - Both supporting and critical perspectives

4. **Framing Risk (15%)**
   - Loaded/sensational language detected
   - One-sided framing patterns
   - Passive voice hiding agency
   - Excessive emphasis or emotion

### How To Interpret

- **High (78%+):** Multiple diverse sources, strong evidence, neutral framing
- **Medium (50-77%):** Some sources, decent evidence, minor framing issues
- **Low (<50%):** Single source, weak evidence, or significant framing concerns

**Remember:** Even "High" is not "Truth" - always read original sources!

## Responsible Use Guidelines

**Do:**
- ✅ Read original sources provided
- ✅ Compare different perspectives
- ✅ Check when articles were published
- ✅ Note what's agreed by all sources
- ✅ Look for missing context

**Don't:**
- ❌ Treat confidence score as truth
- ❌ Share stories without reading sources
- ❌ Make accusations based on framing analysis alone
- ❌ Assume high score = article is accurate
- ❌ Use this to avoid reading professional journalism

## API for Developers

TruthLens exposes REST APIs for building custom tools:

```bash
# Get latest stories
curl http://localhost:8000/stories

# Get specific story
curl http://localhost:8000/stories/{story-id}

# Get AI debate
curl 'http://localhost:8000/stories/{story-id}/debate?language=en&format=text'

# Get AI debate in Hindi
curl 'http://localhost:8000/stories/{story-id}/debate?language=hi_hinglish&format=text'
```

See `API.md` for complete documentation.

## Configuration

### Environment Variables
Create `backend/.env`:

```
OLLAMA_MODEL=llama2        # or: mistral, neural-chat, qwen2.5
STORY_CLUSTER_THRESHOLD=0.78
JWT_SECRET=your-secret-key
```

### News Sources
Edit `backend/seed_data.py` to customize default sources.

### Credibility Baselines
Adjust per-source credibility in admin panel (0.0 to 1.0 scale).

## Troubleshooting

### Services won't start
```bash
# Check Docker
docker ps
docker-compose logs

# Restart
docker-compose restart
```

### High memory usage
- Ollama needs 4-6GB RAM
- Use smaller models: mistral, neural-chat instead of llama2
- Close other applications

### Slow article processing
- First run is slow (downloading embeddings)
- Check celery worker: `docker-compose logs celery_worker`
- This is normal and gets faster after initial setup

### Database errors
```bash
# Reset (WARNING: Deletes all data)
docker-compose down -v
docker-compose up -d postgres
```

## Privacy & Security

### What We Track
- News articles and metadata
- Your (optional) admin actions
- System logs only

### What We DON'T Track
- Reader identities
- Reading patterns
- Personal information
- Browsing history

### Data Storage
All data stored locally:
- PostgreSQL database
- Qdrant vectors
- Ollama models
- No external APIs required (after setup)

## Advanced Topics

### Custom Ollama Models

```bash
# Download different model
docker exec truthlens-ollama ollama pull mistral

# Tell app to use it
# Edit backend/.env: OLLAMA_MODEL=mistral
# Restart: docker-compose restart backend
```

### Extending LLM Providers

See `app/services/llm/base.py` to add OpenAI, Claude, Gemini, etc.

### Adding Custom Scoring Signals

Edit `app/services/credibility/deterministic_scorer.py`

### Development Workflow

```bash
# Backend changes auto-reload
# Frontend changes auto-reload via next dev

# Terminal 1: Check backend logs
docker-compose logs -f backend

# Terminal 2: Check worker logs
docker-compose logs -f celery_worker

# Terminal 3: Check frontend logs
docker-compose logs -f frontend
```

## Contributing

Found a bug? Have an idea? Contributions welcome!

See `CONTRIBUTING.md` for guidelines.

## Resources

- [README.md](README.md) - Complete overview
- [SETUP.md](SETUP.md) - Detailed setup guide
- [API.md](API.md) - API documentation
- [config.py](config.py) - Configuration reference

## Support

- 🐛 Report bugs on GitHub Issues
- 💬 Discuss on GitHub Discussions
- 📖 Check documentation first

## License

[Specify open-source license]

---

**Happy news reading!** 📰🔍

Remember: Consider multiple perspectives, read original sources, and think critically!
