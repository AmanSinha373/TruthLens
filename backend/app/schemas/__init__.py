from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional, List, Dict, Any
from uuid import UUID


# Common schemas
class ConfidenceSchemaBase(BaseModel):
    source_credibility_score: float
    article_evidence_score: float
    cross_source_confidence_score: float
    framing_risk_score: float
    overall_confidence_score: float
    confidence_label: str
    positive_signals: List[str]
    negative_signals: List[str]
    explanation: str


# Source schemas
class SourceBase(BaseModel):
    name: str
    base_url: Optional[str] = None
    rss_url: str
    country: str = "India"
    language: str = "en"
    category: Optional[str] = None
    enabled: bool = True
    credibility_baseline: float = 0.5


class SourceCreate(SourceBase):
    pass


class SourceUpdate(BaseModel):
    name: Optional[str] = None
    base_url: Optional[str] = None
    rss_url: Optional[str] = None
    country: Optional[str] = None
    language: Optional[str] = None
    category: Optional[str] = None
    enabled: Optional[bool] = None
    credibility_baseline: Optional[float] = None


class SourceResponse(SourceBase):
    id: UUID
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True


# Article schemas
class ArticleBase(BaseModel):
    title: str
    url: str
    canonical_url: Optional[str] = None
    author: Optional[str] = None
    published_at: Optional[datetime] = None
    raw_summary: Optional[str] = None
    content_text: Optional[str] = None
    content_hash: Optional[str] = None
    language: str = "en"
    category: Optional[str] = None
    region: Optional[str] = None


class ArticleCreate(ArticleBase):
    source_id: UUID


class ArticleResponse(ArticleBase):
    id: UUID
    source_id: UUID
    embedding_status: str
    cluster_status: str
    fetched_at: datetime
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True


# Claim schema
class ClaimSchema(BaseModel):
    text: str
    source_article_ids: List[UUID]
    source_urls: List[str]
    confidence: float
    claim_type: str = "fact"  # fact, claim, opinion, analysis


# Timeline schema
class TimelineEventSchema(BaseModel):
    time: datetime
    event: str
    source_urls: List[str]


# Source comparison schema
class SourceComparisonSchema(BaseModel):
    source_name: str
    url: str
    headline: str
    emphasis: str
    unique_claims: List[str]
    tone: str
    evidence_quality: str


# Summary schemas
class StorySummaryBase(BaseModel):
    neutral_headline: str
    short_summary: str
    bullet_summary: List[str]
    common_facts: List[Dict[str, Any]]
    disputed_claims: List[Dict[str, Any]]
    missing_context: List[str]
    timeline: List[TimelineEventSchema]
    source_comparison: List[SourceComparisonSchema]
    uncertainty_note: str
    citations: List[Dict[str, str]]


class StorySummaryCreate(StorySummaryBase):
    story_id: UUID
    generated_by_model: str = "ollama"
    prompt_version: str = "1.0"


class StorySummaryResponse(StorySummaryBase):
    id: UUID
    story_id: UUID
    generated_by_model: str
    prompt_version: str
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True


# Debate schemas
class DebateLines(BaseModel):
    speaker: str  # Dr. X, Er. Ambi, Mr. Jojo
    text: str
    timestamp: Optional[float] = None


class StoryDebateBase(BaseModel):
    language: str = "en"  # en, hi_hinglish
    format: str = "text"  # text, podcast
    transcript_json: List[DebateLines]
    transcript_text: str


class StoryDebateCreate(StoryDebateBase):
    story_id: UUID
    generated_by_model: str = "ollama"
    prompt_version: str = "1.0"


class StoryDebateResponse(StoryDebateBase):
    id: UUID
    story_id: UUID
    generated_by_model: str
    prompt_version: str
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True


# Story schemas
class StoryBase(BaseModel):
    neutral_title: str
    category: Optional[str] = None
    region: Optional[str] = None
    language: str = "en"
    status: str = "active"


class StoryCreate(StoryBase):
    confidence_score: Optional[float] = None
    confidence_level: Optional[str] = None


class StoryUpdate(BaseModel):
    neutral_title: Optional[str] = None
    category: Optional[str] = None
    region: Optional[str] = None
    status: Optional[str] = None
    confidence_score: Optional[float] = None
    confidence_level: Optional[str] = None


class StoryArticleResponse(BaseModel):
    article_id: UUID
    similarity_score: Optional[float]
    is_primary: bool
    article: ArticleResponse
    
    class Config:
        from_attributes = True


class StoryResponse(StoryBase):
    id: UUID
    confidence_level: Optional[str]
    confidence_score: Optional[float]
    source_count: int
    first_seen_at: datetime
    last_updated_at: datetime
    created_at: datetime
    updated_at: datetime
    story_articles: Optional[List[StoryArticleResponse]] = []
    
    class Config:
        from_attributes = True


class StoryDetailResponse(StoryResponse):
    summaries: List[StorySummaryResponse] = []
    debates: List[StoryDebateResponse] = []


# Job schemas
class JobBase(BaseModel):
    job_type: str
    status: str = "pending"
    result: Optional[Dict[str, Any]] = None
    error_message: Optional[str] = None


class JobResponse(JobBase):
    id: UUID
    started_at: Optional[datetime]
    completed_at: Optional[datetime]
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True


# Auth schemas
class LoginRequest(BaseModel):
    username: str
    password: str


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    expires_in: int


class UserResponse(BaseModel):
    id: UUID
    username: str
    email: str
    is_admin: bool
    is_active: bool
    created_at: datetime
    
    class Config:
        from_attributes = True
