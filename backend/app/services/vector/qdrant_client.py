from qdrant_client import QdrantClient
from qdrant_client.models import Distance, VectorParams, PointStruct, Filter, FieldCondition, MatchValue
from typing import List, Dict, Any, Optional
from uuid import UUID
from app.config import settings
from app.core.logging import logger


class QdrantVectorStore:
    """Vector store using Qdrant for article embeddings"""
    
    COLLECTION_NAME = "articles"
    
    def __init__(self, url: str = None, embedding_dim: int = 384):
        self.url = url or settings.QDRANT_URL
        self.client = QdrantClient(url=self.url, prefer_grpc=False)
        self.embedding_dim = embedding_dim
        self._ensure_collection()
    
    def _ensure_collection(self):
        """Create collection if it doesn't exist"""
        try:
            self.client.get_collection(self.COLLECTION_NAME)
            logger.info(f"Collection {self.COLLECTION_NAME} already exists")
        except Exception:
            logger.info(f"Creating collection {self.COLLECTION_NAME}")
            self.client.create_collection(
                collection_name=self.COLLECTION_NAME,
                vectors_config=VectorParams(size=self.embedding_dim, distance=Distance.COSINE),
            )
    
    def add_article(
        self,
        article_id: UUID,
        embedding: List[float],
        metadata: Dict[str, Any]
    ) -> bool:
        """Add an article embedding to the vector store"""
        try:
            point = PointStruct(
                id=hash(str(article_id)) % (2**31),  # Convert UUID to positive int
                vector=embedding,
                payload=metadata
            )
            self.client.upsert(
                collection_name=self.COLLECTION_NAME,
                points=[point]
            )
            return True
        except Exception as e:
            logger.error(f"Error adding article to vector store: {str(e)}")
            return False
    
    def search_similar(
        self,
        embedding: List[float],
        limit: int = 10,
        score_threshold: float = 0.5
    ) -> List[Dict[str, Any]]:
        """Search for similar articles"""
        try:
            results = self.client.search(
                collection_name=self.COLLECTION_NAME,
                query_vector=embedding,
                limit=limit,
                score_threshold=score_threshold,
            )
            
            return [
                {
                    "article_id": result.payload.get("article_id"),
                    "similarity_score": result.score,
                    **{k: v for k, v in result.payload.items() if k != "article_id"}
                }
                for result in results
            ]
        except Exception as e:
            logger.error(f"Error searching vector store: {str(e)}")
            return []
    
    def health_check(self) -> bool:
        """Check if Qdrant is available"""
        try:
            self.client.get_collections()
            return True
        except Exception as e:
            logger.error(f"Qdrant health check failed: {str(e)}")
            return False


# Global instance
_vector_store_instance = None


def get_vector_store(embedding_dim: int = 384) -> QdrantVectorStore:
    """Get or create vector store instance"""
    global _vector_store_instance
    
    if _vector_store_instance is None:
        _vector_store_instance = QdrantVectorStore(embedding_dim=embedding_dim)
    
    return _vector_store_instance
