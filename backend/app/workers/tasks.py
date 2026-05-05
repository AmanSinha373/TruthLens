import asyncio
from uuid import UUID
from sqlalchemy.orm import Session
from app.workers.celery_app import celery_app
from app.db.session import SessionLocal
from app.models import Article, Source, Story, StoryArticle
from app.services.ingestion.rss_ingestor import RSSIngestor, ContentExtractor
from app.services.embeddings.embedding_provider import get_embedding_provider
from app.services.vector.qdrant_client import get_vector_store
from app.services.clustering.story_clusterer import StoryClusterer
from app.services.ingestion import get_or_create_article, compute_article_hash
from app.services.credibility.credibility_service import CredibilityService
from app.core.logging import logger


@celery_app.task
def ingest_rss_feed(source_id: str):
    """Ingest a single RSS feed"""
    db = SessionLocal()
    try:
        source = db.query(Source).filter(Source.id == UUID(source_id)).first()
        if not source or not source.enabled:
            logger.warning(f"Source {source_id} not found or disabled")
            return {"status": "failed", "reason": "Source not found"}
        
        # Fetch RSS
        ingestor = RSSIngestor()
        feed = asyncio.run(ingestor.fetch_feed(source.rss_url))
        
        if not feed:
            return {"status": "failed", "reason": "Could not fetch feed"}
        
        # Parse entries
        articles = ingestor.parse_entries(feed, str(source.id), source.name, source.base_url or "")
        
        if not articles:
            return {"status": "success", "articles_count": 0}
        
        # Get existing URLs to avoid duplicates
        existing_urls = [a.url for a in db.query(Article.url).filter(Article.source_id == source.id).all()]
        
        # Process each article
        for article_data in articles:
            # Skip if already exists
            if article_data["url"] in existing_urls:
                continue
            
            # Create or get article
            article = get_or_create_article(db, source.id, **article_data)
            
            # Mark for embedding
            article.embedding_status = "pending"
            db.commit()
            
            # Queue embedding task
            embed_article.delay(str(article.id))
        
        return {"status": "success", "articles_count": len(articles)}
        
    except Exception as e:
        logger.error(f"Error ingesting feed: {str(e)}")
        return {"status": "failed", "reason": str(e)}
    finally:
        db.close()


@celery_app.task
def embed_article(article_id: str):
    """Generate embedding for an article"""
    db = SessionLocal()
    try:
        article = db.query(Article).filter(Article.id == UUID(article_id)).first()
        if not article:
            logger.warning(f"Article {article_id} not found")
            return {"status": "failed"}
        
        # Get embedding provider
        embedding_provider = get_embedding_provider()
        
        # Prepare text for embedding
        text_to_embed = f"{article.title} {article.raw_summary or article.content_text or ''}"[:1000]
        
        # Generate embedding
        embedding = embedding_provider.embed_text(text_to_embed)
        
        # Store in vector DB
        vector_store = get_vector_store()
        metadata = {
            "article_id": str(article.id),
            "source_id": str(article.source_id),
            "source_name": article.source.name,
            "title": article.title,
            "url": article.url,
            "published_at": article.published_at.isoformat() if article.published_at else None,
            "category": article.category,
            "language": article.language,
        }
        
        vector_store.add_article(article.id, embedding, metadata)
        
        # Update status
        article.embedding_status = "completed"
        db.commit()
        
        # Queue clustering task
        cluster_article.delay(str(article.id))
        
        return {"status": "success"}
        
    except Exception as e:
        logger.error(f"Error embedding article: {str(e)}")
        if db:
            article = db.query(Article).filter(Article.id == UUID(article_id)).first()
            if article:
                article.embedding_status = "failed"
                db.commit()
        return {"status": "failed", "reason": str(e)}
    finally:
        db.close()


@celery_app.task
def cluster_article(article_id: str):
    """Cluster an article into stories"""
    db = SessionLocal()
    try:
        article = db.query(Article).filter(Article.id == UUID(article_id)).first()
        if not article:
            return {"status": "failed"}
        
        # Get vector store and clustering service
        vector_store = get_vector_store()
        clusterer = StoryClusterer()
        
        # Search for similar articles
        similar = vector_store.search_similar(
            embedding=[0] * 384,  # Placeholder - would need actual embedding
            limit=10
        )
        
        # Simple clustering: create or attach to story
        if not similar:
            # Create new story
            story = Story(
                neutral_title=article.title,
                category=article.category,
                region=article.region,
                language=article.language,
                source_count=1,
            )
            db.add(story)
            db.flush()
            
            # Attach article
            story_article = StoryArticle(
                story_id=story.id,
                article_id=article.id,
                is_primary=True,
            )
            db.add(story_article)
        else:
            # Attach to most similar story
            best_match = similar[0]
            story_article = StoryArticle(
                story_id=UUID(best_match.get("story_id")),
                article_id=article.id,
                similarity_score=best_match.get("similarity_score"),
            )
            db.add(story_article)
        
        article.cluster_status = "completed"
        db.commit()
        
        return {"status": "success"}
        
    except Exception as e:
        logger.error(f"Error clustering article: {str(e)}")
        return {"status": "failed", "reason": str(e)}
    finally:
        db.close()


@celery_app.task
def compute_credibility_scores(article_id: str):
    """Compute credibility scores for an article"""
    db = SessionLocal()
    try:
        article = db.query(Article).filter(Article.id == UUID(article_id)).first()
        if not article:
            return {"status": "failed"}
        
        # Compute score
        credibility_service = CredibilityService()
        score_data = credibility_service.compute_article_credibility(
            article,
            article.source,
            db
        )
        
        # Save
        credibility_service.save_credibility_score(article.id, score_data, db)
        
        return {"status": "success"}
        
    except Exception as e:
        logger.error(f"Error computing credibility: {str(e)}")
        return {"status": "failed", "reason": str(e)}
    finally:
        db.close()
