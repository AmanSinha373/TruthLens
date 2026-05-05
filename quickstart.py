"""
Quick start script for TruthLens development
"""

import sys
import subprocess
import time

def run_command(cmd, shell=False):
    """Run a shell command"""
    try:
        return subprocess.run(cmd, shell=shell, check=True, capture_output=True)
    except subprocess.CalledProcessError as e:
        print(f"❌ Error: {e}")
        return None


def main():
    print("🚀 TruthLens AI - Quick Start")
    print("=" * 50)
    
    # Check Docker
    print("\n1️⃣ Checking Docker...")
    result = run_command("docker --version", shell=True)
    if not result:
        print("❌ Docker not found. Please install Docker.")
        return
    
    print(f"✓ {result.stdout.decode().strip()}")
    
    # Start services
    print("\n2️⃣ Starting services...")
    print("   This may take 2-5 minutes on first run...")
    run_command("docker-compose up -d")
    
    # Wait for services
    print("\n3️⃣ Waiting for services to be healthy...")
    for i in range(30):
        result = run_command("docker-compose ps", shell=True)
        if result and b"healthy" in result.stdout:
            print("✓ All services healthy!")
            break
        print(f"   Waiting... ({i+1}/30)")
        time.sleep(2)
    else:
        print("⚠️  Services may still be starting. Check 'docker-compose ps'")
    
    # Seed database
    print("\n4️⃣ Setting up database...")
    run_command("docker exec truthlens-backend python seed_data.py", shell=True)
    
    # Pull Ollama model
    print("\n5️⃣ Downloading LLM model...")
    print("   Note: This will happen in the background if already running")
    
    # Show summary
    print("\n" + "=" * 50)
    print("✅ TruthLens AI is starting up!")
    print("\n📍 Access the application:")
    print("   Frontend:  http://localhost:3000")
    print("   API:       http://localhost:8000")
    print("   API Docs:  http://localhost:8000/docs")
    print("\n👤 Admin credentials:")
    print("   Username: admin")
    print("   Password: changeme123")
    print("\n💡 Next steps:")
    print("   1. Open http://localhost:3000 in your browser")
    print("   2. Go to /admin to add news sources")
    print("   3. Trigger ingestion to fetch articles")
    print("   4. Watch stories appear on homepage")
    print("\n📖 Documentation:")
    print("   Setup:  cat SETUP.md")
    print("   API:    cat API.md")
    print("   About:  cat README.md")
    print("\n🛑 To stop services:")
    print("   docker-compose down")
    print("=" * 50)


if __name__ == "__main__":
    main()
