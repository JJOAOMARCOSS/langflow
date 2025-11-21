"""
CICLO 2 - REFACTOR PHASE
Código refatorado usando a constante MINIMUM_KEY_LENGTH e documentação melhorada
"""

def validate_api_key(api_key: str | None) -> None:
    """Validate API key format and existence.
    
    Performs comprehensive validation of API keys to ensure they meet
    security requirements before processing. Validates both existence
    and minimum length requirements.
    
    Args:
        api_key: The API key string to validate. Can be None or empty string.
    
    Raises:
        InvalidAPIKeyError: If the API key is None, empty, or shorter than
                           the minimum required length (32 characters).
    
    Examples:
        >>> validate_api_key("a" * 32)  # Valid: exactly 32 chars
        >>> validate_api_key("a" * 64)  # Valid: more than 32 chars
        >>> validate_api_key(None)  # Raises InvalidAPIKeyError
        >>> validate_api_key("")  # Raises InvalidAPIKeyError
        >>> validate_api_key("short")  # Raises InvalidAPIKeyError
    """
    from langflow.exceptions.auth import InvalidAPIKeyError
    
    # Validate that API key exists and is not empty
    if api_key is None:
        raise InvalidAPIKeyError("API key cannot be None")
    
    if not api_key:  # Checks for empty string and other falsy values
        raise InvalidAPIKeyError("API key cannot be empty")
    
    # Validate minimum length using the constant defined at module level
    # MINIMUM_KEY_LENGTH = 32 (definida no topo do arquivo utils.py)
    if len(api_key) < MINIMUM_KEY_LENGTH:
        raise InvalidAPIKeyError(
            f"API key must be at least {MINIMUM_KEY_LENGTH} characters long"
        )
