from sklearn.metrics.pairwise import cosine_similarity
from typing import List, Dict, Any
from uuid import UUID
from app.config import settings
from app.core.logging import logger


class StoryClusterer:
    """Clusters articles into stories based on embedding similarity"""
    
    def __init__(self, threshold: float = None):
        self.threshold = threshold or settings.STORY_CLUSTER_THRESHOLD
    
    def calculate_similarity(self, embedding1: List[float], embedding2: List[float]) -> float:
        """Calculate cosine similarity between two embeddings"""
        try:
            similarity = cosine_similarity([embedding1], [embedding2])[0][0]
            return float(similarity)
        except Exception as e:
            logger.error(f"Error calculating similarity: {str(e)}")
            return 0.0
    
    def find_best_match(
        self,
        article_embedding: List[float],
        candidate_embeddings: List[Dict[str, Any]]
    ) -> Dict[str, Any] | None:
        """
        Find the best matching story cluster for an article.
        
        Args:
            article_embedding: The embedding of the new article
            candidate_embeddings: List of candidate story embeddings with metadata
            
        Returns:
            Best matching candidate or None if no match above threshold
        """
        best_match = None
        best_similarity = 0.0
        
        for candidate in candidate_embeddings:
            similarity = self.calculate_similarity(article_embedding, candidate["embedding"])
            
            if similarity > best_similarity:
                best_similarity = similarity
                best_match = candidate
        
        if best_similarity >= self.threshold:
            return {**best_match, "similarity_score": best_similarity}
        
        return None
    
    def merge_embeddings(self, embeddings: List[List[float]]) -> List[float]:
        """
        Create a merged embedding for a story from multiple article embeddings.
        Uses simple averaging.
        """
        try:
            import numpy as np
            merged = np.mean(embeddings, axis=0)
            return merged.tolist()
        except Exception as e:
            logger.error(f"Error merging embeddings: {str(e)}")
            return embeddings[0] if embeddings else []
