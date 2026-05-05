#!/bin/bash

# TruthLens Development Environment Setup
# This script sets up the complete development environment

set -e

echo "🚀 TruthLens AI - Development Setup"
echo "===================================="
echo ""

# Check prerequisites
echo "📋 Checking prerequisites..."

if ! command -v docker &> /dev/null; then
    echo "❌ Docker not found. Please install Docker"
    exit 1
fi

if ! command -v docker-compose &> /dev/null; then
    echo "❌ Docker Compose not found. Please install Docker Compose"
    exit 1
fi

echo "✓ Docker is installed"
echo "✓ Docker Compose is installed"
echo ""

# Create environment file
echo "🔧 Setting up environment..."

if [ ! -f "backend/.env" ]; then
    cat > backend/.env << 'EOF'
DATABASE_URL=postgresql://truthlens_user:truthlens_pass_dev@postgres:5432/truthlens_db
REDIS_URL=redis://redis:6379/0
QDRANT_URL=http://qdrant:6333
OLLAMA_BASE_URL=http://ollama:11434
OLLAMA_MODEL=llama2
JWT_SECRET=dev-secret-key-change-in-production
DEBUG=true
CELERY_BROKER_URL=redis://redis:6379/0
CELERY_RESULT_BACKEND=redis://redis:6379/0
EOF
    echo "✓ Created .env file"
else
    echo "✓ .env file already exists"
fi

# Build containers
echo ""
echo "🐳 Building Docker containers..."
docker-compose build --quiet 2>/dev/null || docker-compose build

echo "✓ Containers built"
echo ""

# Start services
echo "🚀 Starting services..."
docker-compose up -d 2>/dev/null || docker-compose up -d

echo "✓ Services started"
echo ""

# Wait for services to be healthy
echo "⏳ Waiting for services to be healthy (this may take 2-5 minutes)..."
max_attempts=60
attempt=0

while [ $attempt -lt $max_attempts ]; do
    if docker-compose ps | grep -q "healthy"; then
        echo "✓ Services are healthy"
        break
    fi
    
    attempt=$((attempt + 1))
    if [ $((attempt % 10)) -eq 0 ]; then
        echo "   Still waiting... ($attempt/$max_attempts)"
    fi
    sleep 1
done

if [ $attempt -eq $max_attempts ]; then
    echo "⚠️  Some services may still be starting. Check status with: docker-compose ps"
fi

echo ""

# Seed database
echo "🌱 Seeding database..."
docker exec -it truthlens-backend python seed_data.py 2>/dev/null || true

echo ""
echo "===================================="
echo "✅ Setup complete!"
echo "===================================="
echo ""
echo "📍 Access the application:"
echo "   Frontend:  http://localhost:3000"
echo "   API:       http://localhost:8000"
echo "   API Docs:  http://localhost:8000/docs"
echo "   Admin:     http://localhost:3000/admin"
echo ""
echo "👤 Admin Credentials:"
echo "   Username: admin"
echo "   Password: changeme123"
echo ""
echo "📚 Documentation:"
echo "   - README.md: Complete documentation"
echo "   - SETUP.md: Detailed setup guide"
echo "   - API.md: API endpoint documentation"
echo ""
echo "💡 Next steps:"
echo "   1. Open http://localhost:3000 in your browser"
echo "   2. Go to /admin and login"
echo "   3. Add news sources or use defaults"
echo "   4. Run ingestion to fetch articles"
echo "   5. Browse stories as they appear"
echo ""
echo "🛠️ Useful commands:"
echo "   View logs:      docker-compose logs -f backend"
echo "   Stop services:  docker-compose down"
echo "   Restart:        docker-compose restart"
echo "   Shell access:   docker exec -it truthlens-backend bash"
echo ""
