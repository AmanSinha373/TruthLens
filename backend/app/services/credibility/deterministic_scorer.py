import re
from typing import List, Dict, Any
from app.core.logging import logger


class DeterministicCredibilityScorer:
    """Deterministic credibility scoring without LLM dependency"""
    
    # Loaded/sensational words that indicate potential bias
    LOADED_WORDS = {
        "shocking": 3,
        "bombshell": 3,
        "scandal": 2,
        "outrage": 2,
        "exclusive": 2,
        "must-see": 3,
        "unbelievable": 3,
        "astound": 2,
        "devastated": 2,
        "crushing": 2,
        "absurd": 2,
        "insane": 2,
    }
    
    EMOTIONAL_WORDS = {
        "love": 1,
        "hate": 1,
        "criminal": 2,
        "terrorist": 2,
        "evil": 2,
        "hero": 1,
        "villain": 1,
        "betrayal": 2,
        "tragedy": 1,
    }
    
    def score_article_evidence(self, article: Dict[str, Any]) -> float:
        """
        Score article based on evidence indicators.
        
        Signals:
        - has author (+0.15)
        - has publish date (+0.15)
        - content length >= 500 chars (+0.10)
        - content length >= 1000 chars (+0.05)
        - has quoted text (+0.15)
        - has links/references (+0.10)
        - avoids extreme loaded language (-0.15)
        """
        score = 0.3  # Base score
        
        # Author signal
        if article.get("author"):
            score += 0.15
        
        # Publish date signal
        if article.get("published_at"):
            score += 0.15
        
        # Content length signals
        content = article.get("content_text", "")
        if len(content) >= 1000:
            score += 0.15
        elif len(content) >= 500:
            score += 0.10
        
        # Quote detection
        quote_pattern = r'["\'].*?["\']'
        if len(re.findall(quote_pattern, content)) > 0:
            score += 0.15
        
        # Link detection
        link_pattern = r'https?://\S+'
        if len(re.findall(link_pattern, content)) > 0:
            score += 0.10
        
        # Penalize extreme loaded language
        text_lower = (content + article.get("title", "")).lower()
        loaded_count = sum(1 for word in self.LOADED_WORDS if word in text_lower)
        if loaded_count > 3:
            score -= 0.15
        
        return min(max(score, 0.0), 1.0)
    
    def score_cross_source_confidence(
        self,
        article_count: int,
        source_diversity: int = 1,
        has_primary_source: bool = False
    ) -> float:
        """
        Score based on cross-source signals.
        
        Signals:
        - multiple sources (+0.10 per source up to 0.40)
        - diverse sources (+0.15)
        - has primary source (+0.20)
        """
        score = 0.2  # Base score for single story match
        
        # Multiple sources
        source_bonus = min((article_count - 1) * 0.10, 0.40)
        score += source_bonus
        
        # Source diversity
        if source_diversity > 1:
            score += 0.15
        
        # Primary source signal
        if has_primary_source:
            score += 0.20
        
        return min(max(score, 0.0), 1.0)
    
    def score_framing_risk(self, article: Dict[str, Any]) -> float:
        """
        Score framing/bias risk.
        Returns inverse score (higher = lower risk).
        
        Risk indicators:
        - excessive loaded words
        - sensational headline
        - one-sided phrasing
        - anonymous-only sourcing
        """
        risk_score = 0.0  # Start at 0 risk
        
        text = (article.get("content_text", "") + article.get("title", "")).lower()
        
        # Count loaded/emotional words
        loaded_count = sum(1 for word in self.LOADED_WORDS if word in text)
        emotional_count = sum(1 for word in self.EMOTIONAL_WORDS if word in text)
        
        risk_score += min(loaded_count * 0.15, 0.50)
        risk_score += min(emotional_count * 0.10, 0.30)
        
        # Check for question mark in headline (often sensational)
        if "?" in article.get("title", ""):
            risk_score += 0.10
        
        # Check for excessive ALL CAPS words
        caps_words = len(re.findall(r'\b[A-Z]{2,}\b', text))
        if caps_words > 5:
            risk_score += 0.15
        
        # Passive voice analysis (simple)
        passive_pattern = r'\b(is|are|was|were)\s+(\w+ed)\b'
        passive_count = len(re.findall(passive_pattern, text))
        if passive_count > len(text.split()) * 0.10:  # More than 10% passive
            risk_score += 0.10
        
        # Return inverse (1 - risk)
        return max(0.0, 1.0 - risk_score)
    
    def calculate_overall_confidence(
        self,
        source_credibility: float,
        article_evidence: float,
        cross_source_confidence: float,
        framing_risk: float
    ) -> tuple[float, str]:
        """
        Calculate overall confidence score.
        Weighing:
        - source credibility: 25%
        - article evidence: 25%
        - cross-source confidence: 35%
        - framing risk (inverse): 15%
        """
        overall = (
            source_credibility * 0.25 +
            article_evidence * 0.25 +
            cross_source_confidence * 0.35 +
            framing_risk * 0.15
        )
        
        # Determine label
        if overall >= 0.78:
            label = "High"
        elif overall >= 0.50:
            label = "Medium"
        else:
            label = "Low"
        
        return overall, label
