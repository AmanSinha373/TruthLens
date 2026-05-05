import uuid
from datetime import datetime
from sqlalchemy import Column, String, DateTime, Boolean, Float, Text, Integer, ForeignKey, JSON
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from app.db.session import Base


class Source(Base):
    __tablename__ = "sources"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    name = Column(String(255), nullable=False, unique=True)
    base_url = Column(String(2000))
    rss_url = Column(String(2000), nullable=False)
    country = Column(String(50), default="India")
    language = Column(String(50), default="en")
    category = Column(String(100))
    enabled = Column(Boolean, default=True)
    credibility_baseline = Column(Float, default=0.5)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    articles = relationship("Article", back_populates="source", cascade="all, delete-orphan")


class Article(Base):
    __tablename__ = "articles"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    source_id = Column(UUID(as_uuid=True), ForeignKey("sources.id"), nullable=False)
    title = Column(String(500), nullable=False)
    url = Column(String(2000), nullable=False)
    canonical_url = Column(String(2000))
    author = Column(String(255))
    published_at = Column(DateTime)
    fetched_at = Column(DateTime, default=datetime.utcnow)
    raw_summary = Column(Text)
    content_text = Column(Text)
    content_hash = Column(String(64), unique=True)
    language = Column(String(50), default="en")
    category = Column(String(100))
    region = Column(String(100))
    embedding_status = Column(String(50), default="pending")  # pending, completed, failed
    cluster_status = Column(String(50), default="pending")  # pending, completed, failed
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    source = relationship("Source", back_populates="articles")
    story_articles = relationship("StoryArticle", back_populates="article", cascade="all, delete-orphan")


class Story(Base):
    __tablename__ = "stories"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    neutral_title = Column(String(500), nullable=False)
    category = Column(String(100))
    region = Column(String(100))
    language = Column(String(50), default="en")
    status = Column(String(50), default="active")  # active, archived, sensitive
    confidence_level = Column(String(50))  # Low, Medium, High
    confidence_score = Column(Float)
    source_count = Column(Integer, default=1)
    first_seen_at = Column(DateTime, default=datetime.utcnow)
    last_updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    story_articles = relationship("StoryArticle", back_populates="story", cascade="all, delete-orphan")
    summaries = relationship("StorySummary", back_populates="story", cascade="all, delete-orphan")
    debates = relationship("StoryDebate", back_populates="story", cascade="all, delete-orphan")


class StoryArticle(Base):
    __tablename__ = "story_articles"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    story_id = Column(UUID(as_uuid=True), ForeignKey("stories.id"), nullable=False)
    article_id = Column(UUID(as_uuid=True), ForeignKey("articles.id"), nullable=False)
    similarity_score = Column(Float)
    is_primary = Column(Boolean, default=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    story = relationship("Story", back_populates="story_articles")
    article = relationship("Article", back_populates="story_articles")


class StorySummary(Base):
    __tablename__ = "story_summaries"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    story_id = Column(UUID(as_uuid=True), ForeignKey("stories.id"), nullable=False)
    neutral_headline = Column(String(500))
    short_summary = Column(Text)
    bullet_summary = Column(JSON)
    common_facts = Column(JSON)
    disputed_claims = Column(JSON)
    missing_context = Column(JSON)
    timeline = Column(JSON)
    source_comparison = Column(JSON)
    uncertainty_note = Column(Text)
    citations = Column(JSON)
    generated_by_model = Column(String(100))
    prompt_version = Column(String(50))
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    story = relationship("Story", back_populates="summaries")


class StoryDebate(Base):
    __tablename__ = "story_debates"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    story_id = Column(UUID(as_uuid=True), ForeignKey("stories.id"), nullable=False)
    language = Column(String(50), default="en")  # en, hi_hinglish
    format = Column(String(50), default="text")  # text, podcast
    transcript_json = Column(JSON)
    transcript_text = Column(Text)
    generated_by_model = Column(String(100))
    prompt_version = Column(String(50))
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    story = relationship("Story", back_populates="debates")


class CredibilityScore(Base):
    __tablename__ = "credibility_scores"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    article_id = Column(UUID(as_uuid=True), ForeignKey("articles.id"), nullable=False, unique=True)
    source_credibility_score = Column(Float)
    article_evidence_score = Column(Float)
    cross_source_confidence_score = Column(Float)
    framing_risk_score = Column(Float)
    overall_confidence_score = Column(Float)
    confidence_label = Column(String(50))
    positive_signals = Column(JSON)
    negative_signals = Column(JSON)
    explanation = Column(Text)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)


class AuditLog(Base):
    __tablename__ = "audit_logs"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    action = Column(String(100), nullable=False)
    entity_type = Column(String(100))
    entity_id = Column(UUID(as_uuid=True))
    changes = Column(JSON)
    created_at = Column(DateTime, default=datetime.utcnow)


class Job(Base):
    __tablename__ = "jobs"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    job_type = Column(String(100), nullable=False)  # ingestion, embedding, clustering, etc
    status = Column(String(50), default="pending")  # pending, running, completed, failed
    result = Column(JSON)
    error_message = Column(Text)
    started_at = Column(DateTime)
    completed_at = Column(DateTime)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)


class User(Base):
    __tablename__ = "users"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    username = Column(String(100), nullable=False, unique=True)
    email = Column(String(255), nullable=False, unique=True)
    hashed_password = Column(String(255))
    is_admin = Column(Boolean, default=False)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
