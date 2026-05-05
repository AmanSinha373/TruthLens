from typing import List, Dict, Any
from app.core.logging import logger


class FramingAnalyzer:
    """Analyzes framing and bias indicators in articles"""
    
    def detect_loaded_terms(self, text: str) -> List[Dict[str, str]]:
        """Detect loaded/charged language terms"""
        loaded_indicators = [
            ("corrupt", "integrity questioning"),
            ("steal", "legal judgment language"),
            ("conspiracy", "unproven allegation pattern"),
            ("exposed", "revelatory framing"),
            ("scandal", "sensationalism"),
            ("tragedy", "emotional framing"),
            ("criminal", "legal language without context"),
            ("abuse", "serious accusation"),
            ("blame", "attribution without evidence"),
        ]
        
        results = []
        text_lower = text.lower()
        
        for term, risk_type in loaded_indicators:
            if term in text_lower:
                results.append({
                    "term": term,
                    "risk_type": risk_type,
                    "explanation": f"'{term}' is charged language that may indicate loaded framing"
                })
        
        return results
    
    def detect_framing_patterns(
        self,
        title: str,
        content: str,
        source_name: str
    ) -> List[Dict[str, str]]:
        """Detect common framing patterns"""
        patterns = []
        text = (title + " " + content).lower()
        
        # Sensational headline pattern: question marks or exclamations
        if "?" in title or "!" in title:
            patterns.append({
                "pattern": "sensational_headline",
                "evidence": "Title contains question mark or exclamation",
                "severity": "low",
            })
        
        # One-sided framing: only one perspective mentioned
        perspective_markers = ["on the other hand", "however", "but", "controversy", "dispute"]
        if not any(marker in text for marker in perspective_markers):
            patterns.append({
                "pattern": "one_sided_framing",
                "evidence": "No opposing perspective mentioned",
                "severity": "medium",
            })
        
        # Absence of attribution
        attribution_markers = ["said", "said", "reported", "stated", "claimed", "according to"]
        attribution_count = sum(1 for marker in attribution_markers if marker in text)
        if attribution_count == 0 and len(content.split()) > 100:
            patterns.append({
                "pattern": "low_attribution",
                "evidence": "Few or no attributed statements",
                "severity": "high",
            })
        
        return patterns
    
    def compare_framing(self, articles: List[Dict[str, Any]]) -> Dict[str, Any]:
        """
        Compare framing across multiple articles on same story.
        
        Returns:
            - common_focus: What all sources emphasize
            - emphasis_variations: How each source emphasizes differently
            - framing_notes: Notable framing differences
        """
        
        if not articles:
            return {"common_focus": [], "emphasis_variations": {}, "framing_notes": []}
        
        # Simple keyword analysis for common focus
        all_headlines = " ".join([a.get("title", "") for a in articles])
        words = all_headlines.split()
        word_freq = {}
        for word in words:
            if len(word) > 5:  # Filter short words
                word_freq[word] = word_freq.get(word, 0) + 1
        
        common_keywords = [word for word, count in word_freq.items() if count > 1]
        
        # Track emphasis per source
        emphasis_variations = {}
        for article in articles:
            source = article.get("source_name", "Unknown")
            title = article.get("title", "")
            emphasis_variations[source] = {
                "headline": title[:100],
                "length": len(article.get("content_text", "")),
            }
        
        # Generate framing notes
        framing_notes = []
        if len(articles) > 1:
            headlines = [a.get("title", "") for a in articles]
            if len(set(headlines)) > len(headlines) * 0.7:
                framing_notes.append({
                    "note": "Significant headline differences across sources",
                    "severity": "medium",
                })
        
        return {
            "common_focus": common_keywords[:10],
            "emphasis_variations": emphasis_variations,
            "framing_notes": framing_notes,
        }
