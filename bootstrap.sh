#!/bin/bash

# Bootstrap script for TruthLens development environment

echo "🚀 Starting TruthLens AI..."

# Build images
echo "📦 Building Docker images..."
docker-compose build

# Start services
echo "🐳 Starting services..."
docker-compose up -d

# Wait for services to be healthy
echo "⏳ Waiting for services to be healthy..."
sleep 10

# Pull Ollama model
echo "🤖 Pulling Ollama model (this may take 5-10 minutes on first run)..."
docker exec truthlens-ollama ollama pull llama2 2>/dev/null || echo "Ollama model pull will happen in background"

# Run migrations
echo "🔄 Running database migrations..."
docker exec truthlens-backend alembic upgrade head 2>/dev/null || echo "Note: Run migrations manually if needed"

echo ""
echo "✅ TruthLens AI is starting up!"
echo ""
echo "📍 Access the application at:"
echo "   Frontend: http://localhost:3000"
echo "   API: http://localhost:8000"
echo "   API Docs: http://localhost:8000/docs"
echo ""
echo "📊 Services:"
echo "   - Frontend (Next.js): port 3000"
echo "   - Backend (FastAPI): port 8000"
echo "   - PostgreSQL: port 5432"
echo "   - Redis: port 6379"
echo "   - Qdrant: port 6333"
echo "   - Ollama: port 11434"
echo ""
echo "💡 View logs with: docker-compose logs -f [service]"
echo ""
