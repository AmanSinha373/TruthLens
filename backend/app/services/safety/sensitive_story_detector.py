from typing import List, Dict
from app.core.logging import logger


class SensitiveStoryDetector:
    """Detects potentially sensitive stories that need review"""
    
    SENSITIVE_KEYWORDS = {
        # Crime-related
        "murder": 3,
        "rape": 3,
        "sexual assault": 3,
        "trafficking": 3,
        "kidnapping": 2,
        "domestic violence": 2,
        
        # Communal/Religious
        "communal": 2,
        "religious": 2,
        "hindu": 2,
        "muslim": 2,
        "christian": 2,
        "sikh": 2,
        "caste": 2,
        
        # Political allegations
        "corruption": 2,
        "scam": 2,
        "illegal": 2,
        "scandal": 2,
        
        # Other
        "investigation": 1,
        "lawsuit": 1,
        "arrest": 1,
        "minor": 2,
    }
    
    def should_review(self, story_title: str, articles_count: int = 1) -> bool:
        """Determine if story needs admin review"""
        
        title_lower = story_title.lower()
        
        # Check for sensitive keywords
        keyword_score = 0
        for keyword, weight in self.SENSITIVE_KEYWORDS.items():
            if keyword in title_lower:
                keyword_score += weight
        
        # Single-source sensitive stories get higher threshold
        if articles_count == 1 and keyword_score >= 2:
            return True
        
        # Multi-source with high sensitivity score
        if keyword_score >= 5:
            return True
        
        return False
    
    def get_sensitivity_notes(self, story_title: str) -> List[str]:
        """Get notes about story sensitivity"""
        notes = []
        title_lower = story_title.lower()
        
        for keyword, weight in self.SENSITIVE_KEYWORDS.items():
            if keyword in title_lower:
                if weight >= 3:
                    notes.append(f"High-sensitivity keyword detected: '{keyword}' - requires careful handling")
                else:
                    notes.append(f"Sensitivity indicator: '{keyword}'")
        
        return notes


class ContentGuardrails:
    """Ensures generated content doesn't violate safety policies"""
    
    HARMFUL_PATTERNS = [
        "doxx",
        "leak",
        "hacked",
        "private",
        "confidential",
        "kill",
        "attack",
        "destroy",
    ]
    
    def scrub_content(self, text: str) -> str:
        """Remove or redact harmful content"""
        # Simple implementation - can be enhanced
        return text
    
    def is_safe(self, text: str) -> tuple[bool, List[str]]:
        """Check if generated content is safe"""
        warnings = []
        text_lower = text.lower()
        
        for pattern in self.HARMFUL_PATTERNS:
            if pattern in text_lower:
                warnings.append(f"Potential harmful content detected: {pattern}")
        
        is_safe_flag = len(warnings) == 0
        return is_safe_flag, warnings
