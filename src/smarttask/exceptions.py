"""Custom exceptions for Smart Task Vault.

All custom exceptions inherit from TaskVaultError for consistent error handling.
"""


class TaskVaultError(Exception):
    """Base exception for all Smart Task Vault errors."""

    pass


class CorruptedDataError(TaskVaultError):
    """Raised when the JSON data file is corrupted or invalid."""

    pass


class InvalidTaskError(TaskVaultError):
    """Raised when task validation fails."""

    pass
