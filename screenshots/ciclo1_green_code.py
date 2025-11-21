"""
CICLO 1 - GREEN PHASE
Implementação mínima para passar nos testes CT01 e CT02
"""

def validate_api_key(api_key: str | None) -> None:
    """Validate API key format and existence.
    
    Args:
        api_key: The API key to validate
    
    Raises:
        InvalidAPIKeyError: If API key is invalid
    """
    from langflow.exceptions.auth import InvalidAPIKeyError
    
    # Ciclo 1: Validar se não é None ou vazio
    if api_key is None:
        raise InvalidAPIKeyError("API key cannot be None")
    
    if api_key == "":
        raise InvalidAPIKeyError("API key cannot be empty")
