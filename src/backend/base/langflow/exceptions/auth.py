"""Authentication-related exceptions."""


class InvalidAPIKeyError(Exception):
    """Raised when an API key is invalid or malformed."""

    def __init__(self, message: str) -> None:
        """Initialize the exception with a descriptive message.
        
        Args:
            message: Description of why the API key is invalid
        """
        self.message = message
        super().__init__(self.message)
