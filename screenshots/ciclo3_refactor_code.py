"""
CICLO 3 - REFACTOR PHASE (VERSÃO FINAL)
Código refatorado com documentação completa, comentários explicativos
e tratamento de exceções adequado
"""

def validate_api_key(api_key: str | None) -> None:
    """Validate API key format and existence.
    
    Performs comprehensive validation of API keys to ensure they meet
    security requirements before processing. Validates existence, minimum
    length, and hexadecimal format.
    
    Args:
        api_key: The API key string to validate. Must be a valid hexadecimal
                string of at least 32 characters.
    
    Raises:
        InvalidAPIKeyError: If the API key is None, empty, shorter than
                           32 characters, or contains non-hexadecimal characters.
    
    Security Notes:
        - API keys must be at least 32 characters (defined by MINIMUM_KEY_LENGTH)
        - Only hexadecimal characters (0-9, a-f, A-F) are allowed
        - This ensures compatibility with cryptographic key formats
    
    Examples:
        >>> # Valid keys
        >>> validate_api_key("abc123def456789012345678901234ab")  # 32 hex chars
        >>> validate_api_key("A1B2C3D4E5F67890" * 2)  # 32 chars, uppercase OK
        
        >>> # Invalid keys (raise InvalidAPIKeyError)
        >>> validate_api_key(None)  # None
        >>> validate_api_key("")  # Empty
        >>> validate_api_key("short")  # Too short
        >>> validate_api_key("g" * 32)  # Invalid hex character 'g'
    """
    from langflow.exceptions.auth import InvalidAPIKeyError
    
    # Step 1: Validate that API key exists and is not empty
    if api_key is None:
        raise InvalidAPIKeyError("API key cannot be None")
    
    if not api_key:  # Checks for empty string and other falsy values
        raise InvalidAPIKeyError("API key cannot be empty")
    
    # Step 2: Validate minimum length using the constant defined at module level
    # MINIMUM_KEY_LENGTH = 32 (definida no topo do arquivo utils.py)
    if len(api_key) < MINIMUM_KEY_LENGTH:
        raise InvalidAPIKeyError(
            f"API key must be at least {MINIMUM_KEY_LENGTH} characters long"
        )
    
    # Step 3: Validate hexadecimal format
    # Using int() with base 16 is the most reliable way to check hex format
    # It accepts both uppercase and lowercase and validates the entire string
    try:
        int(api_key, 16)
    except ValueError as e:
        raise InvalidAPIKeyError(
            "API key must contain only valid hexadecimal characters (0-9, a-f, A-F)"
        ) from e
