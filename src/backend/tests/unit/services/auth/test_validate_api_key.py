"""Tests for API key validation utility."""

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

    # ==================== CICLO 2: Comprimento Mínimo ====================

    def test_ct03_api_key_length_below_minimum(self):
        """CT03: Raise error when API key is shorter than 32 characters.
        
        Scenario: API key with 31 characters (1 below minimum)
        Expected: InvalidAPIKeyError with message about minimum length
        """
        short_key = "a" * 31  # 31 caracteres
        with pytest.raises(InvalidAPIKeyError) as exc_info:
            validate_api_key(short_key)
        
        assert "at least 32 characters" in str(exc_info.value)

    def test_ct04_api_key_length_exactly_minimum(self):
        """CT04: Accept API key with exactly 32 characters.
        
        Scenario: API key with exactly 32 characters (minimum valid)
        Expected: No exception raised
        """
        valid_key = "a" * 32  # Exatamente 32 caracteres
        # Não deve lançar exceção
        validate_api_key(valid_key)

    def test_ct05_api_key_length_above_minimum(self):
        """CT05: Accept API key with more than 32 characters.
        
        Scenario: API key with 64 characters (well above minimum)
        Expected: No exception raised
        """
        valid_long_key = "a" * 64  # 64 caracteres
        # Não deve lançar exceção
        validate_api_key(valid_long_key)

    # ==================== CICLO 3: Formato Hexadecimal ====================

    def test_ct06_api_key_with_invalid_characters(self):
        """CT06: Raise error when API key contains non-hexadecimal characters.
        
        Scenario: 32-char key with invalid characters (g, z, !, @)
        Expected: InvalidAPIKeyError with message about hexadecimal format
        """
        invalid_key = "g" * 16 + "z" * 8 + "!@#$" + "a" * 4  # 32 chars, não-hex
        with pytest.raises(InvalidAPIKeyError) as exc_info:
            validate_api_key(invalid_key)
        
        assert "hexadecimal" in str(exc_info.value).lower()

    def test_ct07_api_key_valid_hexadecimal(self):
        """CT07: Accept API key with valid hexadecimal characters.
        
        Scenario: 32-char key with only valid hex chars (0-9, a-f)
        Expected: No exception raised
        """
        valid_hex_key = "abc123def456789012345678901234ab"  # 32 chars válidos
        # Não deve lançar exceção
        validate_api_key(valid_hex_key)