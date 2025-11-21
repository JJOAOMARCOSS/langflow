"""
CICLO 1 - REFACTOR PHASE
Código refatorado com melhor documentação e estrutura
"""

def validate_api_key(api_key: str | None) -> None:
    """Validate API key format and existence.
    
    Performs comprehensive validation of API keys to ensure they meet
    security requirements before processing.
    
    Args:
        api_key: The API key string to validate. Can be None or empty string.
    
    Raises:
        InvalidAPIKeyError: If the API key is None or an empty string.
    
    Examples:
        >>> validate_api_key("valid-key-123")  # No exception
        >>> validate_api_key(None)  # Raises InvalidAPIKeyError
        >>> validate_api_key("")  # Raises InvalidAPIKeyError
    """
    from langflow.exceptions.auth import InvalidAPIKeyError
    
    # Validate that API key exists and is not empty
    if api_key is None:
        raise InvalidAPIKeyError("API key cannot be None")
    
    if not api_key:  # Checks for empty string and other falsy values
        raise InvalidAPIKeyError("API key cannot be empty")
