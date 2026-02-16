# Smart Task Vault

A CLI task manager with anti-gravity priority sorting for developers.

## Overview

Smart Task Vault uses a unique physics-based metaphor for task prioritization:
- **High-priority tasks** have zero gravity and "float" to the top
- **Low-priority tasks** are heavy and "sink" to the bottom
- **Completed tasks** sink to the very bottom

## Features (MVP)

- ✅ Add tasks with priority levels (high, medium, low)
- ✅ View tasks sorted by anti-gravity algorithm
- ✅ Mark tasks as complete
- ✅ Delete tasks permanently
- ✅ Beautiful terminal output with color-coding
- ✅ Zero configuration required
- ✅ Cross-platform (Windows, macOS, Linux)

## Installation

### Development Installation

```bash
# Clone the repository
git clone <your-repo-url>
cd smarttask

# Install in editable mode with dev dependencies
pip install -e ".[dev]"
```

## Usage

```bash
# Display version
smarttask version

# Add a task (coming in Story 2.3)
smarttask add "Fix critical bug" --priority high

# View all tasks (coming in Story 3.3)
smarttask view

# Complete a task (coming in Story 4.1)
smarttask complete <task-id>

# Delete a task (coming in Story 4.2)
smarttask delete <task-id>
```

## Development

### Project Structure

```
smarttask/
├── src/smarttask/          # Source code
│   ├── core/               # Business logic (no I/O)
│   ├── storage/            # Data persistence
│   ├── ui/                 # Terminal output formatting
│   ├── cli.py              # CLI entry point
│   └── exceptions.py       # Custom exceptions
├── tests/                  # Test suite
├── pyproject.toml          # Project configuration
└── README.md
```

### Running Tests

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=smarttask --cov-report=term-missing

# Run specific test file
pytest tests/test_cli.py
```

### Code Quality

```bash
# Run linter
ruff check src/ tests/

# Run type checker
mypy src/

# Auto-fix linting issues
ruff check --fix src/ tests/
```

## Technology Stack

- **CLI Framework**: Typer (with Rich for beautiful output)
- **Data Models**: Pydantic (type-safe validation)
- **Testing**: Pytest
- **Code Quality**: Ruff (linting) + MyPy (type checking)

## Architecture

- **Modular Design**: Separation of concerns (core, storage, ui)
- **Type Safety**: Full type hints with MyPy validation
- **Atomic Writes**: Data integrity protection
- **Cross-Platform**: Works on Windows, macOS, and Linux

## Roadmap

### Phase 1: MVP (Current)
- ✅ Project setup (Story 1.1 - Complete)
- 🚧 Task creation and storage (Epic 2)
- 🚧 Anti-gravity viewing (Epic 3)
- 🚧 Task management (Epic 4)
- 🚧 Error handling (Epic 5)
- 🚧 Performance optimization (Epic 6)

### Phase 2: Growth (6-12 months)
- Django web dashboard
- Sync between CLI and web
- Enhanced visualizations
- Task filtering and search

### Phase 3: Future
- Task categories/tags
- Due dates and reminders
- Analytics and insights
- Team collaboration

## Contributing

This is a learning project focused on mastering GitHub workflows. Contributions welcome!

## License

MIT License - See LICENSE file for details

## Author

**zunaisha**

---

**Status**: 🚧 In Development - Story 1.1 Complete
