from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.services.llm.ollama_provider import get_llm_provider
from app.services.vector.qdrant_client import get_vector_store
from app.services.embeddings.embedding_provider import get_embedding_provider
from app.core.logging import logger

router = APIRouter()


@router.get("")
async def health_check():
    """Check system health"""
    health_status = {
        "status": "healthy",
        "components": {},
    }
    
    try:
        # Check LLM
        llm = await get_llm_provider()
        llm_health = await llm.health_check()
        health_status["components"]["llm"] = "healthy" if llm_health else "degraded"
    except Exception as e:
        logger.error(f"LLM health check failed: {str(e)}")
        health_status["components"]["llm"] = "unhealthy"
    
    try:
        # Check Vector Store
        vs = get_vector_store()
        vs_health = vs.health_check()
        health_status["components"]["vector_store"] = "healthy" if vs_health else "unhealthy"
    except Exception as e:
        logger.error(f"Vector store health check failed: {str(e)}")
        health_status["components"]["vector_store"] = "unhealthy"
    
    try:
        # Check Embeddings
        ep = get_embedding_provider()
        health_status["components"]["embeddings"] = "healthy"
    except Exception as e:
        logger.error(f"Embedding health check failed: {str(e)}")
        health_status["components"]["embeddings"] = "unhealthy"
    
    # Check Database
    try:
        db = get_db()
        next(db)
        health_status["components"]["database"] = "healthy"
    except Exception as e:
        logger.error(f"Database health check failed: {str(e)}")
        health_status["components"]["database"] = "unhealthy"
    
    return health_status
