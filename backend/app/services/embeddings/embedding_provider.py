from sentence_transformers import SentenceTransformer
from typing import List
import numpy as np
from app.core.logging import logger


class EmbeddingProvider:
    """Provides embeddings using sentence-transformers"""
    
    def __init__(self, model_name: str = "all-MiniLM-L6-v2"):
        self.model_name = model_name
        try:
            self.model = SentenceTransformer(model_name)
            logger.info(f"Loaded embedding model: {model_name}")
        except Exception as e:
            logger.error(f"Failed to load embedding model: {str(e)}")
            raise
    
    def embed_text(self, text: str) -> List[float]:
        """Embed a single text string"""
        try:
            embedding = self.model.encode(text, convert_to_numpy=False)
            return embedding.tolist() if isinstance(embedding, np.ndarray) else embedding
        except Exception as e:
            logger.error(f"Error embedding text: {str(e)}")
            raise
    
    def embed_texts(self, texts: List[str], batch_size: int = 32) -> List[List[float]]:
        """Embed multiple texts"""
        try:
            embeddings = self.model.encode(texts, batch_size=batch_size, convert_to_numpy=False)
            return [emb.tolist() if isinstance(emb, np.ndarray) else emb for emb in embeddings]
        except Exception as e:
            logger.error(f"Error embedding texts: {str(e)}")
            raise
    
    def get_embedding_dimension(self) -> int:
        """Get the dimension of embeddings"""
        return self.model.get_sentence_embedding_dimension()


# Global instance
_embedding_provider_instance = None


def get_embedding_provider() -> EmbeddingProvider:
    """Get or create embedding provider instance"""
    global _embedding_provider_instance
    
    if _embedding_provider_instance is None:
        _embedding_provider_instance = EmbeddingProvider()
    
    return _embedding_provider_instance
