"""Unit tests for validate_input_and_tweaks function.

Tests cover MC/DC (Modified Condition/Decision Coverage) for the validation logic
that prevents conflicting input_value in request body and tweaks.

Author: João Marcos Moraes de Andrade (222006113)
Course: FGA 0238 - Testes de Software
Activity: PTOSS-3 - Unit Tests (White-box MC/DC)
"""

import pytest
from langflow.api.v1.endpoints import validate_input_and_tweaks
from langflow.api.v1.schemas import SimplifiedAPIRequest
from langflow.exceptions.api import InvalidChatInputError


class TestValidateInputAndTweaks:
    """Test suite for validate_input_and_tweaks() function using MC/DC criteria."""

    # ==================== DECISÕES SIMPLES (CD1, CD2, CD3) ====================

    def test_ct01_no_tweaks_none(self):
        """CT01: Early return when tweaks is None.
        
        Covers: CD1V (not input_request.tweaks = True)
        MC/DC: D1
        """
        request = SimplifiedAPIRequest(
            input_value="test",
            input_type="chat",
            tweaks=None
        )
        # Should not raise any exception
        validate_input_and_tweaks(request)

    def test_ct02_tweaks_empty_dict(self):
        """CT02: Early return when tweaks is empty dict.
        
        Covers: CD1V (not input_request.tweaks = True for empty dict)
        MC/DC: D1
        """
        request = SimplifiedAPIRequest(
            input_value="test",
            input_type="chat",
            tweaks={}
        )
        validate_input_and_tweaks(request)

    def test_ct03_tweak_value_not_dict(self):
        """CT03: Continue when tweak value is not a dict.
        
        Covers: CD1F, CD2V (not isinstance(value, dict) = True)
        MC/DC: D2
        """
        request = SimplifiedAPIRequest(
            input_value="test",
            input_type="chat",
            tweaks={"some_key": "string_value"}  # Not a dict
        )
        validate_input_and_tweaks(request)

    def test_ct04_tweak_no_input_value(self):
        """CT04: Continue when tweak dict has no input_value key.
        
        Covers: CD2F, CD3V (input_value is None = True)
        MC/DC: D3
        """
        request = SimplifiedAPIRequest(
            input_value="test",
            input_type="chat",
            tweaks={"ChatInput": {"other_field": "value"}}  # No input_value
        )
        validate_input_and_tweaks(request)

    # ==================== DECISÃO D4: ChatInput Validation ====================

    def test_ct05_chatinput_conflict_vvv(self):
        """CT05: ChatInput conflict - all conditions True (VVV).
        
        Covers: CD4aV, CD4bV, CD4cV
        MC/DC: D4 Linha 1 - Should RAISE error
        
        Scenario: User passes input_value in both request AND ChatInput tweak
        with input_type="chat"
        """
        request = SimplifiedAPIRequest(
            input_value="request_input",
            input_type="chat",
            tweaks={
                "ChatInput": {
                    "input_value": "tweak_input"
                }
            }
        )
        
        with pytest.raises(InvalidChatInputError) as exc_info:
            validate_input_and_tweaks(request)
        
        assert "cannot pass a tweak with the same name" in str(exc_info.value)

    def test_ct06_chatinput_no_conflict_vvf(self):
        """CT06: ChatInput with different type (VVF).
        
        Covers: CD4aV, CD4bV, CD4cF
        MC/DC: D4 Linha 2 - Tests independence of C (type==chat)
        
        Scenario: ChatInput tweak + request input, but type="text" (not "chat")
        """
        request = SimplifiedAPIRequest(
            input_value="request_input",
            input_type="text",  # Different type
            tweaks={
                "ChatInput": {
                    "input_value": "tweak_input"
                }
            }
        )
        validate_input_and_tweaks(request)  # Should not raise

    def test_ct07_chatinput_no_request_input_vfv(self):
        """CT07: ChatInput tweak but no request input (VFV).
        
        Covers: CD4aV, CD4bF, CD4cV
        MC/DC: D4 Linha 3 - Tests independence of B (has_input)
        
        Scenario: ChatInput tweak exists, but request.input_value is None
        """
        request = SimplifiedAPIRequest(
            input_value=None,  # No request input
            input_type="chat",
            tweaks={
                "ChatInput": {
                    "input_value": "tweak_input"
                }
            }
        )
        validate_input_and_tweaks(request)

    def test_ct08_not_chatinput_fvv(self):
        """CT08: Not a ChatInput key (FVV).
        
        Covers: CD4aF, CD4bV, CD4cV
        MC/DC: D4 Linha 5 - Tests independence of A (ChatInput)
        
        Scenario: Tweak key doesn't contain "ChatInput", even with conflict setup
        """
        request = SimplifiedAPIRequest(
            input_value="request_input",
            input_type="chat",
            tweaks={
                "OtherComponent": {  # Not ChatInput
                    "input_value": "tweak_input"
                }
            }
        )
        validate_input_and_tweaks(request)

    # ==================== DECISÃO D5: TextInput Validation ====================

    def test_ct09_textinput_conflict_vvv(self):
        """CT09: TextInput conflict - all conditions True (VVV).
        
        Covers: CD5aV, CD5bV, CD5cV
        MC/DC: D5 Linha 1 - Should RAISE error
        
        Scenario: User passes input_value in both request AND TextInput tweak
        with input_type="text"
        """
        request = SimplifiedAPIRequest(
            input_value="request_input",
            input_type="text",
            tweaks={
                "TextInput": {
                    "input_value": "tweak_input"
                }
            }
        )
        
        with pytest.raises(InvalidChatInputError) as exc_info:
            validate_input_and_tweaks(request)
        
        assert "cannot pass a tweak with the same name" in str(exc_info.value)

    def test_ct10_textinput_no_conflict_vvf(self):
        """CT10: TextInput with different type (VVF).
        
        Covers: CD5aV, CD5bV, CD5cF
        MC/DC: D5 Linha 2 - Tests independence of F (type==text)
        
        Scenario: TextInput tweak + request input, but type="chat" (not "text")
        """
        request = SimplifiedAPIRequest(
            input_value="request_input",
            input_type="chat",  # Different type
            tweaks={
                "TextInput": {
                    "input_value": "tweak_input"
                }
            }
        )
        validate_input_and_tweaks(request)

    def test_ct11_textinput_no_request_input_vfv(self):
        """CT11: TextInput tweak but no request input (VFV).
        
        Covers: CD5aV, CD5bF, CD5cV
        MC/DC: D5 Linha 3 - Tests independence of E (has_input)
        
        Scenario: TextInput tweak exists, but request.input_value is None
        """
        request = SimplifiedAPIRequest(
            input_value=None,
            input_type="text",
            tweaks={
                "TextInput": {
                    "input_value": "tweak_input"
                }
            }
        )
        validate_input_and_tweaks(request)

    def test_ct12_not_textinput_fvv(self):
        """CT12: Not a TextInput key (FVV).
        
        Covers: CD5aF, CD5bV, CD5cV
        MC/DC: D5 Linha 5 - Tests independence of D (TextInput)
        
        Scenario: Tweak key doesn't contain "TextInput", even with conflict setup
        """
        request = SimplifiedAPIRequest(
            input_value="request_input",
            input_type="text",
            tweaks={
                "OtherComponent": {  # Not TextInput
                    "input_value": "tweak_input"
                }
            }
        )
        validate_input_and_tweaks(request)

    # ==================== TESTES EXTRAS (Edge Cases) ====================

    def test_chatinput_with_space_variant(self):
        """Extra: Test "Chat Input" variant (with space)."""
        request = SimplifiedAPIRequest(
            input_value="test",
            input_type="chat",
            tweaks={
                "Chat Input": {  # With space
                    "input_value": "tweak"
                }
            }
        )
        
        with pytest.raises(InvalidChatInputError):
            validate_input_and_tweaks(request)

    def test_textinput_with_space_variant(self):
        """Extra: Test "Text Input" variant (with space)."""
        request = SimplifiedAPIRequest(
            input_value="test",
            input_type="text",
            tweaks={
                "Text Input": {  # With space
                    "input_value": "tweak"
                }
            }
        )
        
        with pytest.raises(InvalidChatInputError):
            validate_input_and_tweaks(request)

