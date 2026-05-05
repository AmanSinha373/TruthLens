import feedparser
import hashlib
from datetime import datetime
from typing import List, Dict, Any, Optional
from urllib.parse import urlparse, urljoin
import httpx
from app.core.logging import logger


class RSSIngestor:
    """Ingests articles from RSS feeds"""
    
    def __init__(self):
        self.client = httpx.Client(timeout=30.0)
        self.user_agent = "TruthLens AI / 1.0 (+http://localhost:8000/about)"
    
    async def fetch_feed(self, feed_url: str) -> Optional[feedparser.FeedParseResult]:
        """Fetch and parse a single RSS feed"""
        try:
            response = await httpx.AsyncClient().get(
                feed_url,
                headers={"User-Agent": self.user_agent}
            )
            response.raise_for_status()
            
            feed = feedparser.parse(response.content)
            if feed.bozo:
                logger.warning(f"Malformed feed: {feed_url}. Error: {feed.bozo_exception}")
            
            return feed
            
        except Exception as e:
            logger.error(f"Error fetching feed {feed_url}: {str(e)}")
            return None
    
    def parse_entries(
        self,
        feed: feedparser.FeedParseResult,
        source_id: str,
        source_name: str,
        base_url: str
    ) -> List[Dict[str, Any]]:
        """Parse feed entries into article data"""
        articles = []
        
        for entry in feed.entries:
            try:
                article_data = self._extract_entry_data(entry, source_id, source_name, base_url)
                if article_data:
                    articles.append(article_data)
            except Exception as e:
                logger.error(f"Error parsing feed entry: {str(e)}")
                continue
        
        return articles
    
    def _extract_entry_data(
        self,
        entry: Dict[str, Any],
        source_id: str,
        source_name: str,
        base_url: str
    ) -> Optional[Dict[str, Any]]:
        """Extract data from a single feed entry"""
        
        # Get URL
        url = entry.get("link")
        if not url:
            return None
        
        # Ensure absolute URL
        if not url.startswith("http"):
            url = urljoin(base_url, url)
        
        # Get title
        title = entry.get("title", "No Title")
        
        # Get author
        author = None
        if entry.get("author"):
            author = entry.get("author")
        elif entry.get("author_detail"):
            author = entry.get("author_detail", {}).get("name")
        
        # Get summary
        summary = entry.get("summary", "")
        
        # Get publish date
        published_at = None
        if entry.get("published_parsed"):
            published_at = datetime(*entry.published_parsed[:6])
        elif entry.get("updated_parsed"):
            published_at = datetime(*entry.updated_parsed[:6])
        
        # Generate content hash
        content_for_hash = f"{title}{url}".encode("utf-8")
        content_hash = hashlib.sha256(content_for_hash).hexdigest()
        
        return {
            "source_id": source_id,
            "title": title,
            "url": url,
            "canonical_url": url,
            "author": author,
            "published_at": published_at,
            "raw_summary": summary,
            "content_text": summary,  # Will be updated by content extractor
            "content_hash": content_hash,
            "language": "en",
        }


class ArticleFetcher:
    """Fetches full article content from URLs"""
    
    def __init__(self):
        self.client = httpx.Client(timeout=15.0)
        self.user_agent = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
    
    async def fetch_article_content(self, url: str) -> Optional[str]:
        """Fetch article content from URL"""
        try:
            response = await httpx.AsyncClient().get(
                url,
                headers={"User-Agent": self.user_agent},
                follow_redirects=True
            )
            response.raise_for_status()
            
            # Check content type
            content_type = response.headers.get("content-type", "").lower()
            if "text/html" not in content_type:
                logger.warning(f"Unexpected content type for {url}: {content_type}")
                return None
            
            return response.text
            
        except httpx.HTTPError as e:
            logger.warning(f"HTTP error fetching {url}: {str(e)}")
            return None
        except Exception as e:
            logger.error(f"Error fetching article content from {url}: {str(e)}")
            return None


class ContentExtractor:
    """Extracts main article text from HTML"""
    
    def __init__(self):
        try:
            from bs4 import BeautifulSoup
            self.BeautifulSoup = BeautifulSoup
        except ImportError:
            logger.error("BeautifulSoup not available")
            self.BeautifulSoup = None
    
    def extract_text(self, html: str) -> str:
        """Extract main text content from HTML"""
        if not self.BeautifulSoup:
            return ""
        
        try:
            soup = self.BeautifulSoup(html, "html.parser")
            
            # Remove script and style elements
            for script in soup(["script", "style"]):
                script.decompose()
            
            # Get text
            text = soup.get_text()
            
            # Break into lines and remove leading/trailing space on each
            lines = (line.strip() for line in text.splitlines())
            # Break multi-headlines into a line each
            chunks = (phrase.strip() for line in lines for phrase in line.split("  "))
            # Drop blank lines
            text = " ".join(chunk for chunk in chunks if chunk)
            
            # Limit text length
            return text[:5000]
            
        except Exception as e:
            logger.error(f"Error extracting text from HTML: {str(e)}")
            return ""


class Deduplicator:
    """Deduplicates articles by URL and content hash"""
    
    @staticmethod
    def normalize_url(url: str) -> str:
        """Normalize URL for comparison"""
        # Remove query parameters and fragments
        parsed = urlparse(url)
        normalized = f"{parsed.scheme}://{parsed.netloc}{parsed.path}"
        return normalized.lower()
    
    @staticmethod
    def should_skip(existing_urls: List[str], new_url: str) -> bool:
        """Check if URL already exists (normalized)"""
        normalized_new = Deduplicator.normalize_url(new_url)
        normalized_existing = [Deduplicator.normalize_url(url) for url in existing_urls]
        
        return normalized_new in normalized_existing
