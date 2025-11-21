"""
CICLO 1 - TESTES
Casos de teste CT01 e CT02
"""

import pytest
from langflow.services.auth.utils import validate_api_key
from langflow.exceptions.auth import InvalidAPIKeyError


class TestValidateAPIKey:
    """Test suite for validate_api_key() function using TDD approach."""

    # ==================== CICLO 1: Chave Não Vazia ====================

    def test_ct01_api_key_is_none(self):
        """CT01: Raise error when API key is None.
        
        Scenario: API key is None
        Expected: InvalidAPIKeyError with specific message
        """
        with pytest.raises(InvalidAPIKeyError) as exc_info:
            validate_api_key(None)
        
        assert "API key cannot be None" in str(exc_info.value)

    def test_ct02_api_key_is_empty_string(self):
        """CT02: Raise error when API key is empty string.
        
        Scenario: API key is empty string ""
        Expected: InvalidAPIKeyError with specific message
        """
        with pytest.raises(InvalidAPIKeyError) as exc_info:
            validate_api_key("")
        
        assert "API key cannot be empty" in str(exc_info.value)
