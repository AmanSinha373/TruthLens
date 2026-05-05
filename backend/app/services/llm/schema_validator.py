import json
from typing import Optional, Dict, Any


def try_parse_json_from_response(response: str) -> Optional[Dict[str, Any]]:
    """Try to extract and parse JSON from LLM response"""
    # Try direct JSON parse first
    try:
        return json.loads(response)
    except json.JSONDecodeError:
        pass
    
    # Try to find JSON block in response
    start_idx = response.find('{')
    end_idx = response.rfind('}')
    
    if start_idx != -1 and end_idx != -1 and end_idx > start_idx:
        try:
            json_str = response[start_idx:end_idx + 1]
            return json.loads(json_str)
        except json.JSONDecodeError:
            pass
    
    return None
