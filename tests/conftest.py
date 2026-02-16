"""Pytest configuration and shared fixtures."""

import pytest


@pytest.fixture
def temp_vault_dir(tmp_path):
    """Provide a temporary directory for vault testing."""
    vault_dir = tmp_path / ".smarttask"
    vault_dir.mkdir()
    return vault_dir
