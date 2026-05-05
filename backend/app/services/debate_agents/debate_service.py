from typing import Dict, Any, Optional, List
from sqlalchemy.orm import Session
from uuid import UUID
from app.models import Story, StoryArticle, StoryDebate, Article
from app.services.llm.ollama_provider import get_llm_provider
from app.services.summarization.prompts import DEBATE_PROMPT_EN, DEBATE_PROMPT_HI
from app.core.logging import logger


class DebateService:
    """Service for generating AI debate discussions"""
    
    async def generate_debate(
        self,
        story_id: UUID,
        language: str = "en",
        format_type: str = "text",
        db: Optional[Session] = None
    ) -> Optional[Dict[str, Any]]:
        """
        Generate debate for a story.
        
        Args:
            story_id: ID of the story
            language: "en" or "hi_hinglish"
            format_type: "text" or "podcast"
            db: Database session
            
        Returns:
            Debate data or None if failed
        """
        try:
            # Get LLM provider
            llm = await get_llm_provider()
            
            # Prepare articles and summary
            if db:
                story = db.query(Story).filter(Story.id == story_id).first()
                if not story:
                    logger.error(f"Story {story_id} not found")
                    return None
                
                story_articles = db.query(StoryArticle).filter(
                    StoryArticle.story_id == story_id
                ).all()
                
                articles_text = self._format_articles(story_articles, db)
                
                # Get existing summary if any
                summary_text = f"Story: {story.neutral_title}"
                
            else:
                articles_text = "No articles loaded"
                summary_text = "No summary loaded"
            
            # Select prompt
            if language == "hi_hinglish":
                prompt = DEBATE_PROMPT_HI.format(
                    story_summary=summary_text,
                    articles_text=articles_text
                )
            else:
                prompt = DEBATE_PROMPT_EN.format(
                    story_summary=summary_text,
                    articles_text=articles_text
                )
            
            # Generate
            response = await llm.generate(prompt)
            
            if isinstance(response, dict):
                return response
            else:
                logger.warning(f"LLM returned string instead of structured output")
                return {"raw_response": response}
                
        except Exception as e:
            logger.error(f"Error generating debate: {str(e)}")
            return None
    
    def _format_articles(self, story_articles: List[StoryArticle], db: Session) -> str:
        """Format articles for debate prompt"""
        articles_text = []
        
        for sa in story_articles:
            article = sa.article
            text = f"""
Source: {article.source.name}
Title: {article.title}
URL: {article.url}
Content: {article.raw_summary or article.content_text or "No content"}
"""
            articles_text.append(text)
        
        return "\n".join(articles_text)
    
    def save_debate(
        self,
        story_id: UUID,
        debate_data: Dict[str, Any],
        language: str = "en",
        format_type: str = "text",
        db: Optional[Session] = None
    ) -> Optional[StoryDebate]:
        """Save generated debate to database"""
        if not db:
            return None
        
        try:
            # Convert to transcript text
            speakers = debate_data.get("speakers", [])
            transcript_text = "\n".join([
                f"{s.get('speaker', 'Unknown')}: {s.get('text', '')}"
                for s in speakers
            ])
            
            debate = StoryDebate(
                story_id=story_id,
                language=language,
                format=format_type,
                transcript_json=debate_data,
                transcript_text=transcript_text,
                generated_by_model="ollama",
                prompt_version="1.0",
            )
            
            db.add(debate)
            db.commit()
            db.refresh(debate)
            
            logger.info(f"Saved debate for story {story_id}")
            return debate
            
        except Exception as e:
            logger.error(f"Error saving debate: {str(e)}")
            db.rollback()
            return None
