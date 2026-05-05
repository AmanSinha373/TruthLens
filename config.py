"""
Configuration and settings for TruthLens
"""

# Default news sources for initial setup
DEFAULT_SOURCES = [
    {
        "name": "Indian Express",
        "rss_url": "https://indianexpress.com/feed/",
        "genre": "general",
        "credibility": 0.80,
    },
    {
        "name": "The Hindu",
        "rss_url": "https://feeds.thehindu.com/thehindu",
        "genre": "general",
        "credibility": 0.80,
    },
    {
        "name": "NDTV",
        "rss_url": "https://feeds.ndtv.com/ndtv/india",
        "genre": "general",
        "credibility": 0.75,
    },
    {
        "name": "Hindustan Times",
        "rss_url": "https://hindustantimes.feedsportal.com/c/34254/f/534975/index.rss",
        "genre": "general",
        "credibility": 0.75,
    },
    {
        "name": "BBC News India",
        "rss_url": "http://feeds.bbc.co.uk/news/world/asia_india/rss.xml",
        "genre": "general",
        "credibility": 0.85,
    },
]

# Clustering parameters
CLUSTERING_CONFIG = {
    "similarity_threshold": 0.78,
    "min_articles_per_story": 1,
    "embedding_model": "all-MiniLM-L6-v2",
}

# Credibility scoring weights
CREDIBILITY_WEIGHTS = {
    "source_credibility": 0.25,
    "article_evidence": 0.25,
    "cross_source_agreement": 0.35,
    "framing_risk": 0.15,
}

# Confidence labels
CONFIDENCE_THRESHOLDS = {
    "high": 0.78,
    "medium": 0.50,
    "low": 0.0,
}

# LLM configuration
LLM_CONFIG = {
    "default_model": "llama2",
    "max_tokens": 1000,
    "temperature": 0.7,
}

# Debate personas
DEBATE_PERSONAS = {
    "dr_x": {
        "name": "Dr. X",
        "role": "Policy and governance expert",
        "style": "analytical, careful with claims",
    },
    "er_ambi": {
        "name": "Er. Ambi",
        "role": "Data and systems analyst",
        "style": "evidence-focused, practical",
    },
    "mr_jojo": {
        "name": "Mr. Jojo",
        "role": "Common citizen perspective",
        "style": "direct, practical impact focus",
    },
}

# Summary guidelines
SUMMARY_GUIDELINES = """
- Be neutral and evidence-backed
- Every claim must cite sources
- Separate fact from speculation
- Acknowledge uncertainty
- Do not make political judgments
- Do not target individuals or groups
"""

# Safety settings
SAFETY_CONFIG = {
    "max_content_length": 10000,
    "require_review_sensitive": True,
    "flag_criminal_allegations": True,
    "flag_communal_content": True,
    "flag_personal_attacks": True,
}
