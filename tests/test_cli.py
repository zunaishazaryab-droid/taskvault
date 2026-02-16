"""Tests for CLI commands."""

from typer.testing import CliRunner

from smarttask.cli import app

runner = CliRunner()


def test_version_command():
    """Test that the version command displays version information."""
    result = runner.invoke(app, ["version"])

    assert result.exit_code == 0
    assert "Smart Task Vault" in result.stdout
    assert "0.1.0" in result.stdout


def test_help_command():
    """Test that the help command works."""
    result = runner.invoke(app, ["--help"])

    assert result.exit_code == 0
    assert "Smart Task Vault" in result.stdout
    assert "Manage tasks with anti-gravity priority sorting" in result.stdout
