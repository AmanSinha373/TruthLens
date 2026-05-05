from typing import Dict, Any, Optional, List
from sqlalchemy.orm import Session
from uuid import UUID
from app.models import Story, StoryArticle, StorySummary, Article
from app.services.llm.ollama_provider import get_llm_provider
from app.services.summarization.prompts import SUMMARIZE_STORY_PROMPT_EN, SUMMARIZE_STORY_PROMPT_HI
from app.core.logging import logger


class SummaryService:
    """Service for generating story summaries using LLM"""
    
    async def generate_summary(
        self,
        story_id: UUID,
        language: str = "en",
        db: Optional[Session] = None
    ) -> Optional[Dict[str, Any]]:
        """
        Generate summary for a story.
        
        Args:
            story_id: ID of the story to summarize
            language: "en" or "hi_hinglish"
            db: Database session
            
        Returns:
            Summary data or None if failed
        """
        try:
            # Get LLM provider
            llm = await get_llm_provider()
            
            # Prepare articles text
            if db:
                story_articles = db.query(StoryArticle).filter(
                    StoryArticle.story_id == story_id
                ).all()
                
                articles_text = self._format_articles(story_articles, db)
            else:
                articles_text = "No articles loaded"
            
            # Select prompt
            if language == "hi_hinglish":
                prompt = SUMMARIZE_STORY_PROMPT_HI.format(articles_text=articles_text)
            else:
                prompt = SUMMARIZE_STORY_PROMPT_EN.format(articles_text=articles_text)
            
            # Generate
            response = await llm.generate(prompt)
            
            if isinstance(response, dict):
                return response
            else:
                # Parse as JSON if string
                logger.warning(f"LLM returned string instead of structured output")
                return {"raw_response": response}
                
        except Exception as e:
            logger.error(f"Error generating summary: {str(e)}")
            return None
    
    def _format_articles(self, story_articles: List[StoryArticle], db: Session) -> str:
        """Format articles for prompt"""
        articles_text = []
        
        for sa in story_articles:
            article = sa.article
            text = f"""
Source: {article.source.name}
Title: {article.title}
URL: {article.url}
Published: {article.published_at}
Content: {article.raw_summary or article.content_text or "No content"}

"""
            articles_text.append(text)
        
        return "\n".join(articles_text)
    
    def save_summary(
        self,
        story_id: UUID,
        summary_data: Dict[str, Any],
        language: str = "en",
        db: Optional[Session] = None
    ) -> Optional[StorySummary]:
        """Save generated summary to database"""
        if not db:
            return None
        
        try:
            # Convert to JSON-serializable format
            bullet_summary = summary_data.get("bullet_summary", [])
            common_facts = [
                {"text": f, "sources": []} 
                for f in summary_data.get("common_facts", [])
            ]
            disputed_claims = [
                {"claim": c, "sources": []}
                for c in summary_data.get("disputed_claims", [])
            ]
            
            summary = StorySummary(
                story_id=story_id,
                neutral_headline=summary_data.get("neutral_headline", ""),
                short_summary=summary_data.get("short_summary", ""),
                bullet_summary=bullet_summary,
                common_facts=common_facts,
                disputed_claims=disputed_claims,
                missing_context=summary_data.get("missing_context", []),
                uncertainty_note=summary_data.get("uncertainty_note", ""),
                generated_by_model="ollama",
                prompt_version="1.0",
            )
            
            db.add(summary)
            db.commit()
            db.refresh(summary)
            
            logger.info(f"Saved summary for story {story_id}")
            return summary
            
        except Exception as e:
            logger.error(f"Error saving summary: {str(e)}")
            db.rollback()
            return None
