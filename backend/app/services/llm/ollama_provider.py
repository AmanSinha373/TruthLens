import httpx
import json
from typing import Optional, Dict, Any
from app.services.llm.base import LLMProvider
from app.config import settings
from app.core.logging import logger


class OllamaProvider(LLMProvider):
    """Ollama LLM Provider for local LLM inference"""
    
    def __init__(self, base_url: str = None, model: str = None):
        self.base_url = base_url or settings.OLLAMA_BASE_URL
        self.model = model or settings.OLLAMA_MODEL
        self.client = httpx.AsyncClient(timeout=300.0)
    
    async def generate(self, prompt: str, schema: Optional[type] = None) -> Dict[str, Any] | str:
        """
        Generate text from Ollama
        
        Args:
            prompt: The prompt to send
            schema: Optional Pydantic schema for structured output
            
        Returns:
            Generated text or structured output
        """
        try:
            url = f"{self.base_url}/api/generate"
            
            payload = {
                "model": self.model,
                "prompt": prompt,
                "stream": False,
            }
            
            response = await self.client.post(url, json=payload)
            response.raise_for_status()
            
            result = response.json()
            generated_text = result.get("response", "").strip()
            
            if schema:
                # Try to parse as JSON and validate with schema
                try:
                    data = json.loads(generated_text)
                    return schema(**data).dict()
                except (json.JSONDecodeError, ValueError):
                    logger.warning(f"Could not parse schema from response: {generated_text[:100]}")
                    return {"raw_response": generated_text}
            
            return generated_text
            
        except Exception as e:
            logger.error(f"Error calling Ollama: {str(e)}")
            raise
    
    async def health_check(self) -> bool:
        """Check if Ollama is available"""
        try:
            url = f"{self.base_url}/api/tags"
            response = await self.client.get(url, timeout=5.0)
            return response.status_code == 200
        except Exception as e:
            logger.error(f"Ollama health check failed: {str(e)}")
            return False
    
    async def close(self):
        await self.client.aclose()


class StubOllamaProvider(LLMProvider):
    """Stub provider when Ollama is unavailable - returns deterministic outputs"""
    
    async def generate(self, prompt: str, schema: Optional[type] = None) -> Dict[str, Any] | str:
        """Return stub data"""
        stub_response = "This is a stub response. Ollama is not available. System is running in degraded mode."
        
        if schema:
            return {"raw_response": stub_response}
        return stub_response
    
    async def health_check(self) -> bool:
        return False


# Global instance
_ollama_provider_instance = None


async def get_llm_provider() -> LLMProvider:
    """Get or create LLM provider instance"""
    global _ollama_provider_instance
    
    if _ollama_provider_instance is None:
        provider = OllamaProvider()
        if await provider.health_check():
            _ollama_provider_instance = provider
            logger.info(f"Using Ollama with model: {provider.model}")
        else:
            logger.warning("Ollama not available, using stub provider")
            _ollama_provider_instance = StubOllamaProvider()
    
    return _ollama_provider_instance
