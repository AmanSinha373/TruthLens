from typing import List, Dict, Any
from uuid import UUID
from sqlalchemy.orm import Session
from app.models import Article, Source, CredibilityScore
from app.services.credibility.deterministic_scorer import DeterministicCredibilityScorer
from app.core.logging import logger


class CredibilityService:
    """Service for computing credibility and confidence scores"""
    
    def __init__(self):
        self.scorer = DeterministicCredibilityScorer()
    
    def compute_article_credibility(
        self,
        article: Article,
        source: Source,
        db: Session
    ) -> Dict[str, Any]:
        """
        Compute credibility score for an article.
        
        Returns:
            Credibility result with all components
        """
        # Source credibility (baseline)
        source_credibility_score = source.credibility_baseline
        
        # Article evidence score
        article_data = {
            "title": article.title,
            "author": article.author,
            "published_at": article.published_at,
            "content_text": article.content_text or "",
        }
        article_evidence_score = self.scorer.score_article_evidence(article_data)
        
        # Framing risk score
        framing_risk_score = self.scorer.score_framing_risk(article_data)
        
        # Cross-source confidence (will be calculated when clustering)
        # For now, minimal value
        cross_source_confidence_score = 0.3
        
        # Overall confidence
        overall_score, confidence_label = self.scorer.calculate_overall_confidence(
            source_credibility_score,
            article_evidence_score,
            cross_source_confidence_score,
            framing_risk_score
        )
        
        # Positive signals
        positive_signals = []
        if article.author:
            positive_signals.append("Has attributed author")
        if article.published_at:
            positive_signals.append("Has publication date")
        if article.content_text and len(article.content_text) > 500:
            positive_signals.append("Substantial content length")
        positive_signals.append(f"Source credibility baseline: {source_credibility_score:.1%}")
        
        # Negative signals
        negative_signals = []
        if not article.author:
            negative_signals.append("No identified author")
        if not article.published_at:
            negative_signals.append("Missing publication date")
        if article.content_text and len(article.content_text) < 200:
            negative_signals.append("Brief content - may lack detail")
        
        explanation = (
            f"This article scored {overall_score:.1%} confidence based on: "
            f"source credibility ({source_credibility_score:.0%}), "
            f"evidence indicators ({article_evidence_score:.0%}), "
            f"framing analysis ({framing_risk_score:.0%}), and "
            f"(cross-source factors pending). This is NOT a truth score - "
            f"it indicates how well-supported the reporting appears based on visible signals."
        )
        
        return {
            "source_credibility_score": source_credibility_score,
            "article_evidence_score": article_evidence_score,
            "cross_source_confidence_score": cross_source_confidence_score,
            "framing_risk_score": framing_risk_score,
            "overall_confidence_score": overall_score,
            "confidence_label": confidence_label,
            "positive_signals": positive_signals,
            "negative_signals": negative_signals,
            "explanation": explanation,
        }
    
    def save_credibility_score(
        self,
        article_id: UUID,
        credibility_data: Dict[str, Any],
        db: Session
    ):
        """Save credibility score to database"""
        try:
            # Check if already exists
            existing = db.query(CredibilityScore).filter(
                CredibilityScore.article_id == article_id
            ).first()
            
            if existing:
                db.delete(existing)
            
            score = CredibilityScore(
                article_id=article_id,
                source_credibility_score=credibility_data.get("source_credibility_score"),
                article_evidence_score=credibility_data.get("article_evidence_score"),
                cross_source_confidence_score=credibility_data.get("cross_source_confidence_score"),
                framing_risk_score=credibility_data.get("framing_risk_score"),
                overall_confidence_score=credibility_data.get("overall_confidence_score"),
                confidence_label=credibility_data.get("confidence_label"),
                positive_signals=credibility_data.get("positive_signals"),
                negative_signals=credibility_data.get("negative_signals"),
                explanation=credibility_data.get("explanation"),
            )
            
            db.add(score)
            db.commit()
            logger.info(f"Saved credibility score for article {article_id}")
            
        except Exception as e:
            logger.error(f"Error saving credibility score: {str(e)}")
            db.rollback()
