# Add API Key Validation Utility Function

## Problem
API key validation is currently inconsistent across Langflow endpoints, with scattered validation logic and potential security gaps.

## Proposed Solution
Create a centralized `validate_api_key()` utility function in `src/backend/base/langflow/services/auth/utils.py`.

## Requirements

The function should validate:
1. ✅ API key exists (not `None`)
2. ✅ API key is not empty
3. ✅ API key length ≥ 32 characters (using existing `MINIMUM_KEY_LENGTH`)
4. ✅ API key contains only hexadecimal characters (0-9, a-f, A-F)

## Test Coverage

| Test Case | Description | Expected Result |
|-----------|-------------|-----------------|
| CT01 | API key is `None` | Raise `InvalidAPIKeyError` |
| CT02 | API key is empty string | Raise `InvalidAPIKeyError` |
| CT03 | API key has 31 chars | Raise `InvalidAPIKeyError` |
| CT04 | API key has 32 chars (hex) | Pass validation |
| CT05 | API key has 64 chars (hex) | Pass validation |
| CT06 | API key has invalid chars | Raise `InvalidAPIKeyError` |
| CT07 | API key is valid hex string | Pass validation |

## Implementation Example

```python
from langflow.exceptions.auth import InvalidAPIKeyError

def validate_api_key(api_key: str | None) -> None:
    """Validate API key format and existence."""
    if api_key is None:
        raise InvalidAPIKeyError("API key cannot be None")
    
    if not api_key:
        raise InvalidAPIKeyError("API key cannot be empty")
    
    if len(api_key) < MINIMUM_KEY_LENGTH:
        raise InvalidAPIKeyError(
            f"API key must be at least {MINIMUM_KEY_LENGTH} characters long"
        )
    
    try:
        int(api_key, 16)
    except ValueError as e:
        raise InvalidAPIKeyError(
            "API key must contain only valid hexadecimal characters (0-9, a-f, A-F)"
        ) from e
```

## Acceptance Criteria
- [ ] Function validates all 4 requirements above
- [ ] Raises `InvalidAPIKeyError` with descriptive messages
- [ ] 100% test coverage with 7 test cases
- [ ] Documentation includes usage examples
- [ ] Follows Langflow coding standards

## Labels
`enhancement` `security` `backend` `authentication`
