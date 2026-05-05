from abc import ABC, abstractmethod
from typing import Optional, Dict, Any


class LLMProvider(ABC):
    """Abstract base class for LLM providers"""
    
    @abstractmethod
    async def generate(self, prompt: str, schema: Optional[type] = None) -> Dict[str, Any] | str:
        """
        Generate text or structured output from the LLM.
        
        Args:
            prompt: The prompt to send to the LLM
            schema: Optional Pydantic schema for structured output
            
        Returns:
            Either a string or a dict (if schema is provided)
        """
        pass
    
    @abstractmethod
    async def health_check(self) -> bool:
        """Check if the LLM service is available"""
        pass
