"""CLI entry point for Smart Task Vault.

This module defines all CLI commands using Typer and delegates to core/storage/ui modules.
"""


import typer
from rich.console import Console

app = typer.Typer(
    name="smarttask",
    help="Smart Task Vault - Manage tasks with anti-gravity priority sorting",
    add_completion=False,  # Disable shell completion for MVP
)

console = Console()


@app.command()
def version() -> None:
    """Display the current version of Smart Task Vault."""
    from smarttask import __version__

    console.print(f"[bold cyan]Smart Task Vault[/bold cyan] version {__version__}")
    console.print("A CLI task manager with anti-gravity priority sorting")


@app.command()
def hello() -> None:
    """Test command to verify CLI is working."""
    console.print("[green]OK[/green] Smart Task Vault CLI is working!")
    console.print("Run [cyan]smarttask version[/cyan] to see version info")


def main() -> None:
    """Main entry point for the CLI application."""
    app()


if __name__ == "__main__":
    main()
