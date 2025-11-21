# Issue: Add API Key Validation Utility Function

## 📋 Description

Currently, API key validation in Langflow is inconsistent across different endpoints. This issue proposes implementing a centralized validation utility function to ensure consistent and secure API key handling throughout the application.

## 🎯 Problem Statement

- API key validation logic is scattered across different modules
- No standardized format validation for API keys
- Inconsistent error messages when validation fails
- Potential security risks due to lack of comprehensive validation

## 💡 Proposed Solution

Implement a utility function `validate_api_key()` in `src/backend/base/langflow/services/auth/utils.py` that provides comprehensive API key validation.

### Function Specification

```python
def validate_api_key(api_key: str | None) -> None:
    """Validate API key format and existence.
    
    Args:
        api_key: The API key string to validate
    
    Raises:
        InvalidAPIKeyError: If the API key is invalid
    """
```

### Validation Requirements

The function should validate:

1. **Existence**: API key must not be `None`
2. **Non-empty**: API key must not be an empty string
3. **Minimum Length**: API key must be at least 32 characters (using existing `MINIMUM_KEY_LENGTH` constant)
4. **Hexadecimal Format**: API key must contain only valid hexadecimal characters (0-9, a-f, A-F)

## ✅ Acceptance Criteria

- [ ] Function validates API key is not `None`
- [ ] Function validates API key is not empty
- [ ] Function validates API key meets minimum length requirement (32 characters)
- [ ] Function validates API key contains only hexadecimal characters
- [ ] Function raises `InvalidAPIKeyError` with descriptive error messages
- [ ] All error messages are clear and actionable
- [ ] 100% unit test coverage
- [ ] Tests follow MC/DC (Modified Condition/Decision Coverage) criteria
- [ ] Documentation includes usage examples
- [ ] Code follows Langflow coding standards

## 🧪 Test Cases

The implementation should include the following test cases:

### Cycle 1: Non-empty Validation
- **CT01**: Raise error when API key is `None`
- **CT02**: Raise error when API key is empty string

### Cycle 2: Minimum Length Validation
- **CT03**: Raise error when API key has 31 characters (below minimum)
- **CT04**: Accept API key with exactly 32 characters
- **CT05**: Accept API key with more than 32 characters

### Cycle 3: Hexadecimal Format Validation
- **CT06**: Raise error when API key contains non-hexadecimal characters
- **CT07**: Accept API key with valid hexadecimal characters (0-9, a-f, A-F)

## 📝 Implementation Details

### Files to Create/Modify

1. **Exception Class** (if not exists):
   - File: `src/backend/base/langflow/exceptions/auth.py`
   - Create `InvalidAPIKeyError` exception class

2. **Validation Function**:
   - File: `src/backend/base/langflow/services/auth/utils.py`
   - Add `validate_api_key()` function

3. **Unit Tests**:
   - File: `src/backend/tests/unit/services/auth/test_validate_api_key.py`
   - Implement all 7 test cases with MC/DC coverage

### Example Usage

```python
from langflow.services.auth.utils import validate_api_key
from langflow.exceptions.auth import InvalidAPIKeyError

# Valid API key
try:
    validate_api_key("abc123def456789012345678901234ab")  # OK
except InvalidAPIKeyError as e:
    print(f"Validation failed: {e}")

# Invalid API key - too short
try:
    validate_api_key("short")  # Raises InvalidAPIKeyError
except InvalidAPIKeyError as e:
    print(f"Validation failed: {e}")
```

## 🔒 Security Considerations

- Uses existing `MINIMUM_KEY_LENGTH = 32` constant from `utils.py`
- Validates hexadecimal format to ensure compatibility with cryptographic operations
- Provides clear error messages without exposing sensitive information
- Follows principle of fail-secure (rejects invalid keys)

## 📚 Related Documentation

- [Contributing Guidelines](https://github.com/langflow-ai/langflow/blob/main/CONTRIBUTING.md)
- [Component Testing Guide](https://github.com/langflow-ai/langflow/blob/main/docs/docs/Contributing/contributing-component-tests.mdx)
- [Code of Conduct](https://github.com/langflow-ai/langflow/blob/main/CODE_OF_CONDUCT.md)

## 🏷️ Labels

- `enhancement`
- `security`
- `backend`
- `authentication`
- `good first issue` (if applicable)

## 👥 Additional Context

This implementation follows **Test-Driven Development (TDD)** methodology:
1. Write tests first (Red phase)
2. Implement minimal code to pass tests (Green phase)
3. Refactor for better quality (Refactor phase)

The validation function will improve security and consistency across the Langflow authentication system.

---

**Contributor Checklist:**
- [ ] Follow TDD approach (Red-Green-Refactor)
- [ ] Write comprehensive unit tests
- [ ] Ensure all tests pass
- [ ] Update documentation
- [ ] Follow code style guidelines
- [ ] Add type hints
- [ ] Include docstrings with examples
