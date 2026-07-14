class ApplicationError(Exception):
    """Base domain error."""


class NotFoundError(ApplicationError):
    """Raised when a requested entity does not exist."""


class ProfileNotFoundError(ApplicationError):
    """Raised when the source-of-truth career profile file is missing."""
