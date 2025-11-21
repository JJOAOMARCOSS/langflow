"""
CICLO 2 - GREEN PHASE
Implementação com validação de comprimento mínimo (32 caracteres)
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
    
    # Ciclo 2: Validar comprimento mínimo
    if len(api_key) < 32:
        raise InvalidAPIKeyError("API key must be at least 32 characters long")
