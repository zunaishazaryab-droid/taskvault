---
stepsCompleted: [1, 2, 3, 4]
inputDocuments: ['_bmad-output/planning-artifacts/prd.md', '_bmad-output/planning-artifacts/architecture.md']
---

# smarttask - Epic Breakdown

## Overview

This document provides the complete epic and story breakdown for smarttask, decomposing the requirements from the PRD and Architecture into implementable stories.

## Requirements Inventory

### Functional Requirements

**Task Management:**
- **FR1**: Developer can add a new task with a description and priority level (high, medium, low)
- **FR2**: Developer can view all tasks sorted by priority (anti-gravity: high priority at top, low priority at bottom)
- **FR3**: Developer can mark a task as complete
- **FR4**: Developer can delete a task permanently
- **FR5**: System can persist tasks across sessions using JSON storage

**Priority & Sorting:**
- **FR6**: System can automatically sort tasks using anti-gravity logic (high priority = zero gravity floats to top, low priority = heavy sinks to bottom)
- **FR7**: System can maintain sort order when new tasks are added
- **FR8**: System can move completed tasks to bottom of list (they "sink")

**Visual Display:**
- **FR9**: Developer can see high-priority tasks displayed with bold/highlighted formatting
- **FR10**: Developer can see medium-priority tasks displayed with standard formatting
- **FR11**: Developer can see low-priority tasks displayed with dimmed or standard formatting
- **FR12**: System can display tasks in a clean, readable terminal format
- **FR13**: System can use color-coding to reinforce priority levels

**Data Persistence:**
- **FR14**: System can save all tasks to a JSON file (`tasks.json`)
- **FR15**: System can load tasks from JSON file on startup
- **FR16**: System can handle missing or corrupted JSON files gracefully
- **FR17**: System can support at least 50 tasks without performance degradation

**User Experience:**
- **FR18**: System can complete task addition in under 5 seconds
- **FR19**: System can display task list instantly (< 2 seconds for priority identification)
- **FR20**: System can work with zero configuration (no setup required)
- **FR21**: Developer can use simple, memorable command names

### Non-Functional Requirements

**Performance:**
- **NFR1**: Task addition must complete in under 5 seconds from command execution to confirmation
- **NFR2**: Task list display must render in under 2 seconds, enabling priority identification within that timeframe
- **NFR3**: Command execution (view, complete, delete) must respond in under 100 milliseconds
- **NFR4**: Anti-gravity sorting algorithm must handle 50+ tasks without noticeable performance degradation
- **NFR5**: Application startup time must be under 500 milliseconds

**Reliability:**
- **NFR6**: JSON file writes must be atomic to prevent data corruption on system crashes
- **NFR7**: System must gracefully handle missing `tasks.json` file by creating a new empty vault
- **NFR8**: System must detect and recover from corrupted JSON files without data loss (where possible)
- **NFR9**: All error messages must be clear and actionable for developers
- **NFR10**: System must work consistently across Windows, macOS, and Linux terminals

**Usability:**
- **NFR11**: Command syntax must be intuitive enough that developers can use it without reading documentation
- **NFR12**: Error messages must not display technical stack traces - only user-friendly guidance
- **NFR13**: Visual priority indicators (bold/color) must be immediately recognizable without explanation
- **NFR14**: Zero configuration requirement - tool must work immediately after installation

### Additional Requirements

**From Architecture - Technology Stack:**
- Use Typer framework for CLI (with Rich for terminal output)
- Use Pydantic for data models with type safety
- Use Pytest for testing with 80%+ coverage target
- Use Ruff + MyPy for code quality and type checking
- Implement modern `src/` layout project structure
- Use `pyproject.toml` for configuration (no `setup.py`)

**From Architecture - Implementation Patterns:**
- Follow PEP 8 naming conventions (snake_case for functions, PascalCase for classes)
- Modular structure: `core/` (business logic), `storage/` (I/O), `ui/` (terminal output)
- Custom exception hierarchy (TaskVaultError base class)
- Atomic write pattern for JSON storage (temp file + os.replace())
- Physics-inspired anti-gravity algorithm with gravity score calculation
- Rich console for ALL user-facing output (no plain print statements)

**From Architecture - Project Initialization:**
- **CRITICAL**: Project must be initialized with `src/` layout structure FIRST
- Create `pyproject.toml` with dependencies (typer[all], pydantic, pytest, ruff, mypy)
- Set up pre-commit hooks for automated quality checks
- Initialize git repository

### FR Coverage Map

**Epic 1 - Project Foundation & Setup:**
- FR20: Zero configuration
- Architecture: Project structure, dependencies, pyproject.toml, src/ layout

**Epic 2 - Task Creation & Storage:**
- FR1: Add task with description and priority
- FR5: Persist across sessions
- FR14: Save to JSON file
- FR15: Load from JSON
- FR16: Handle missing/corrupted files
- FR18: Task addition < 5 seconds

**Epic 3 - Anti-Gravity Task Viewing:**
- FR2: View sorted tasks
- FR6: Anti-gravity sorting logic
- FR7: Maintain sort order
- FR9: High-priority bold/highlighted
- FR10: Medium-priority standard
- FR11: Low-priority dimmed
- FR12: Clean terminal format
- FR13: Color-coding
- FR17: Support 50+ tasks
- FR19: Display < 2 seconds

**Epic 4 - Task Completion & Management:**
- FR3: Mark complete
- FR4: Delete task
- FR8: Completed tasks sink
- FR21: Simple command names

**Epic 5 - Error Handling & Cross-Platform Reliability:**
- NFR6: Atomic writes
- NFR7: Handle missing files
- NFR8: Recover from corruption
- NFR9: Clear error messages
- NFR10: Cross-platform
- NFR12: No stack traces
- NFR14: Zero configuration

**Epic 6 - Performance Optimization & Polish:**
- NFR1: Task addition < 5s
- NFR2: Display < 2s
- NFR3: Commands < 100ms
- NFR4: 50+ tasks performance
- NFR5: Startup < 500ms
- NFR11: Intuitive syntax
- NFR13: Recognizable indicators

## Epic List

### Epic 1: Project Foundation & Setup
Developers have a properly structured, testable Python CLI project ready for feature development with modern tooling and best practices in place.

**FRs covered:** FR20, Architecture requirements (project structure, dependencies, src/ layout, pyproject.toml, git initialization)

### Epic 2: Task Creation & Storage
Developers can add tasks with priorities and have them persist reliably across sessions with atomic write protection.

**FRs covered:** FR1, FR5, FR14, FR15, FR16, FR18

### Epic 3: Anti-Gravity Task Viewing
Developers can view their tasks sorted by priority with beautiful visual indicators showing what "floats" to the top, experiencing the core physics-based innovation.

**FRs covered:** FR2, FR6, FR7, FR9, FR10, FR11, FR12, FR13, FR17, FR19

### Epic 4: Task Completion & Management
Developers can complete and delete tasks, seeing completed tasks "sink" to the bottom, completing the full task lifecycle.

**FRs covered:** FR3, FR4, FR8, FR21

### Epic 5: Error Handling & Cross-Platform Reliability
Developers experience graceful error recovery and consistent behavior across all operating systems with user-friendly error messages.

**FRs covered:** NFR6, NFR7, NFR8, NFR9, NFR10, NFR12, NFR14

### Epic 6: Performance Optimization & Polish
Developers experience instant, responsive commands that handle large task lists effortlessly with professional-quality UX.

**FRs covered:** NFR1, NFR2, NFR3, NFR4, NFR5, NFR11, NFR13

---

## Epic 1: Project Foundation & Setup

Developers have a properly structured, testable Python CLI project ready for feature development with modern tooling and best practices in place.

### Story 1.1: Initialize Project Structure

As a developer,
I want a modern Python CLI project with src/ layout and all dependencies configured,
So that I can start implementing features following best practices.

**Acceptance Criteria:**

**Given** I am starting a new Python CLI project
**When** I initialize the project structure
**Then** the following structure exists:
- `src/smarttask/` directory with `__init__.py`
- `tests/` directory with `conftest.py`
- `pyproject.toml` with project metadata
- `.gitignore` for Python projects
- `README.md` with project description

**And** `pyproject.toml` includes dependencies:
- `typer[all]>=0.9.0`
- `pydantic>=2.0.0`

**And** `pyproject.toml` includes dev dependencies:
- `pytest>=7.0.0`
- `pytest-cov>=4.0.0`
- `ruff>=0.1.0`
- `mypy>=1.0.0`

**And** the project is installable with `pip install -e .`
**And** running `python -m smarttask --help` displays help text

### Story 1.2: Set Up Code Quality Tools

As a developer,
I want automated code quality checks configured,
So that all code follows consistent standards and type safety.

**Acceptance Criteria:**

**Given** the project structure exists
**When** I configure code quality tools
**Then** `ruff` configuration is added to `pyproject.toml` with PEP 8 rules
**And** `mypy` configuration is added with strict type checking enabled
**And** running `ruff check src/ tests/` passes with no errors
**And** running `mypy src/` passes with no errors
**And** pre-commit hooks are configured to run ruff and mypy automatically

### Story 1.3: Create Core Module Structure

As a developer,
I want the modular directory structure in place,
So that I can organize code by responsibility (core, storage, ui).

**Acceptance Criteria:**

**Given** the project structure exists
**When** I create the module structure
**Then** `src/smarttask/core/` directory exists with `__init__.py`
**And** `src/smarttask/storage/` directory exists with `__init__.py`
**And** `src/smarttask/ui/` directory exists with `__init__.py`
**And** `src/smarttask/exceptions.py` file exists
**And** `src/smarttask/cli.py` file exists as the CLI entry point
**And** all modules are importable without errors

---

## Epic 2: Task Creation & Storage

Developers can add tasks with priorities and have them persist reliably across sessions with atomic write protection.

### Story 2.1: Create Task Data Model

As a developer,
I want a type-safe Task model using Pydantic,
So that task data is validated automatically and serializes to JSON correctly.

**Acceptance Criteria:**

**Given** I need to represent task data
**When** I create the Task model in `src/smarttask/core/task.py`
**Then** a `Priority` enum exists with HIGH, MEDIUM, LOW values
**And** a `Task` Pydantic model exists with fields:
- `id: str` (UUID4)
- `description: str`
- `priority: Priority`
- `completed: bool = False`
- `created_at: datetime`

**And** the model validates that description is not empty
**And** the model serializes to JSON using `model_dump()`
**And** the model deserializes from JSON using `model_validate()`
**And** unit tests verify validation and serialization

### Story 2.2: Implement JSON Storage Layer

As a developer,
I want atomic JSON file operations for task persistence,
So that task data is never corrupted even if the program crashes.

**Acceptance Criteria:**

**Given** I have Task models to persist
**When** I implement `src/smarttask/storage/json_store.py`
**Then** a `save_tasks_atomic()` function exists that:
- Writes tasks to a temp file first
- Uses `os.replace()` for atomic rename
- Cleans up temp file on error
- Saves to `~/.smarttask/tasks.json`

**And** a `load_tasks()` function exists that:
- Loads tasks from JSON file
- Returns empty list if file doesn't exist
- Raises `CorruptedDataError` if JSON is invalid

**And** unit tests verify atomic writes and error handling
**And** tests simulate crashes during write operations

### Story 2.3: Implement Add Task Command

As a developer,
I want to add tasks with priorities via CLI,
So that I can quickly capture tasks without leaving the terminal.

**Acceptance Criteria:**

**Given** the CLI framework and storage layer exist
**When** I implement the `add` command in `src/smarttask/cli.py`
**Then** running `smarttask add "Task description"` creates a task with medium priority
**And** running `smarttask add "Task" --priority high` creates a high-priority task
**And** running `smarttask add "Task" -p low` creates a low-priority task
**And** the task is saved to JSON file atomically
**And** success message is displayed using Rich console
**And** command completes in under 5 seconds (NFR1)
**And** CLI tests verify all priority options work correctly

### Story 2.4: Handle Missing and Corrupted Files

As a developer,
I want graceful error handling for storage issues,
So that I never lose data or see confusing error messages.

**Acceptance Criteria:**

**Given** the storage layer exists
**When** the JSON file is missing
**Then** the system creates a new empty vault automatically
**And** displays `[yellow]No vault found. Creating new task vault...[/yellow]`

**When** the JSON file is corrupted
**Then** the system backs up the corrupted file to `tasks.json.backup`
**And** creates a new empty vault
**And** displays `[red]✗ Error:[/red] Task vault corrupted. Backup created.`
**And** no stack traces are shown to users (NFR12)

**And** unit tests verify both scenarios
**And** cross-platform compatibility is tested (Windows, macOS, Linux) (NFR10)

---

## Epic 3: Anti-Gravity Task Viewing

Developers can view their tasks sorted by priority with beautiful visual indicators showing what "floats" to the top, experiencing the core physics-based innovation.

### Story 3.1: Implement Anti-Gravity Sorting Algorithm

As a developer,
I want tasks automatically sorted by physics-inspired gravity scores,
So that high-priority tasks visually "float" to the top.

**Acceptance Criteria:**

**Given** I have a list of tasks with different priorities
**When** I implement `src/smarttask/core/sorting.py`
**Then** a `calculate_gravity_score()` function exists that:
- Returns 0.0 for HIGH priority (zero gravity - floats)
- Returns 5.0 for MEDIUM priority
- Returns 10.0 for LOW priority (heavy - sinks)
- Adds time decay factor (age_hours * 0.01)

**And** a `sort_by_gravity()` function exists that:
- Sorts tasks by gravity score (ascending)
- Returns new sorted list (doesn't mutate input)

**And** unit tests verify:
- High priority tasks always appear first
- Medium priority tasks appear in middle
- Low priority tasks appear last
- Older tasks have slightly higher scores
- Algorithm handles 50+ tasks in < 100ms (NFR4)

### Story 3.2: Implement Rich Terminal Formatter

As a developer,
I want beautiful color-coded task display in the terminal,
So that priority levels are immediately recognizable.

**Acceptance Criteria:**

**Given** I have sorted tasks to display
**When** I implement `src/smarttask/ui/formatter.py`
**Then** a `format_task_list()` function exists that:
- Displays high-priority tasks in bold green with ⬆ icon
- Displays medium-priority tasks in standard white
- Displays low-priority tasks in dimmed gray with ⬇ icon
- Shows task ID, description, and priority
- Uses Rich Table for clean formatting

**And** a Rich Console instance is created for all output
**And** unit tests verify formatting for all priority levels
**And** visual indicators are immediately recognizable (NFR13)

### Story 3.3: Implement View Command

As a developer,
I want to view all my tasks sorted by priority,
So that I instantly see what needs my attention.

**Acceptance Criteria:**

**Given** the sorting algorithm and formatter exist
**When** I implement the `view` command in `src/smarttask/cli.py`
**Then** running `smarttask view` displays all tasks sorted by anti-gravity
**And** high-priority tasks appear at the top in bold/highlighted
**And** medium-priority tasks appear in the middle with standard formatting
**And** low-priority tasks appear at the bottom dimmed
**And** completed tasks appear at the very bottom (they "sink")
**And** the display renders in under 2 seconds (NFR2)
**And** command execution responds in under 100ms (NFR3)
**And** the view works with 50+ tasks without degradation (NFR17)

**And** CLI tests verify:
- Empty vault shows helpful message
- Tasks are sorted correctly
- Visual formatting is applied
- Performance meets requirements

---

## Epic 4: Task Completion & Management

Developers can complete and delete tasks, seeing completed tasks "sink" to the bottom, completing the full task lifecycle.

### Story 4.1: Implement Complete Task Command

As a developer,
I want to mark tasks as complete,
So that finished tasks "sink" to the bottom and I can focus on active work.

**Acceptance Criteria:**

**Given** I have tasks in my vault
**When** I implement the `complete` command in `src/smarttask/cli.py`
**Then** running `smarttask complete <task_id>` marks the task as completed
**And** the task's `completed` field is set to `true`
**And** the task is saved to JSON atomically
**And** success message displays: `[green]✓[/green] Task completed!`
**And** when viewing tasks, completed tasks appear at the bottom (FR8)
**And** completed tasks are visually distinct (strikethrough or dimmed)

**And** error handling:
- Invalid task ID shows: `[red]✗ Error:[/red] Task not found`
- Already completed task shows: `[yellow]⚠[/yellow] Task already completed`

**And** command responds in under 100ms (NFR3)
**And** CLI tests verify all scenarios

### Story 4.2: Implement Delete Task Command

As a developer,
I want to permanently delete tasks,
So that I can remove tasks I no longer need.

**Acceptance Criteria:**

**Given** I have tasks in my vault
**When** I implement the `delete` command in `src/smarttask/cli.py`
**Then** running `smarttask delete <task_id>` removes the task permanently
**And** the task is removed from the JSON file atomically
**And** success message displays: `[green]✓[/green] Task deleted`

**And** error handling:
- Invalid task ID shows: `[red]✗ Error:[/red] Task not found`

**And** command responds in under 100ms (NFR3)
**And** CLI tests verify deletion and error cases
**And** command names are simple and memorable (FR21, NFR11)

---

## Epic 5: Error Handling & Cross-Platform Reliability

Developers experience graceful error recovery and consistent behavior across all operating systems with user-friendly error messages.

### Story 5.1: Create Custom Exception Hierarchy

As a developer,
I want a clear exception hierarchy for all vault errors,
So that error handling is consistent and user-friendly.

**Acceptance Criteria:**

**Given** I need to handle various error conditions
**When** I implement `src/smarttask/exceptions.py`
**Then** a `TaskVaultError` base exception exists
**And** a `CorruptedDataError(TaskVaultError)` exception exists
**And** an `InvalidTaskError(TaskVaultError)` exception exists
**And** all exceptions have clear docstrings
**And** unit tests verify exception hierarchy

### Story 5.2: Implement User-Friendly Error Messages

As a developer,
I want helpful error messages without technical jargon,
So that I know exactly what went wrong and how to fix it.

**Acceptance Criteria:**

**Given** various error conditions can occur
**When** I implement error handling across all commands
**Then** no stack traces are shown to users (NFR12)
**And** all errors use Rich console for formatting
**And** error messages are clear and actionable (NFR9)

**Examples:**
- Missing file: `[yellow]No vault found. Creating new task vault...[/yellow]`
- Corrupted data: `[red]✗ Error:[/red] Task vault corrupted. Backup created at tasks.json.backup`
- Invalid priority: `[red]✗ Error:[/red] Priority must be: high, medium, or low`
- Empty description: `[red]✗ Error:[/red] Task description cannot be empty`

**And** all error messages are tested
**And** errors are logged internally for debugging

### Story 5.3: Verify Cross-Platform Compatibility

As a developer,
I want the CLI to work identically on Windows, macOS, and Linux,
So that all developers have the same experience.

**Acceptance Criteria:**

**Given** the CLI is fully implemented
**When** I test on different platforms
**Then** all commands work on Windows, macOS, and Linux (NFR10)
**And** Rich console colors display correctly on all platforms
**And** File paths use `pathlib.Path` for cross-platform compatibility
**And** Atomic writes work correctly on all platforms
**And** JSON file location (`~/.smarttask/`) resolves correctly on all platforms
**And** integration tests verify cross-platform behavior

---

## Epic 6: Performance Optimization & Polish

Developers experience instant, responsive commands that handle large task lists effortlessly with professional-quality UX.

### Story 6.1: Optimize Performance for 50+ Tasks

As a developer,
I want the CLI to handle large task lists without slowdown,
So that I can manage all my work in one place.

**Acceptance Criteria:**

**Given** I have 50+ tasks in my vault
**When** I run any command
**Then** task addition completes in under 5 seconds (NFR1)
**And** task list display renders in under 2 seconds (NFR2)
**And** all commands respond in under 100ms (NFR3)
**And** anti-gravity sorting handles 50+ tasks without degradation (NFR4)
**And** application startup time is under 500ms (NFR5)

**And** performance tests verify:
- Sorting algorithm is O(n log n)
- JSON loading is efficient
- No unnecessary file I/O
- Memory usage is reasonable

### Story 6.2: Enhance Visual Priority Indicators

As a developer,
I want priority levels to be instantly recognizable,
So that I can identify my most important tasks at a glance.

**Acceptance Criteria:**

**Given** I am viewing my task list
**When** I look at the display
**Then** high-priority tasks are immediately recognizable (NFR13)
**And** visual indicators reinforce the physics metaphor:
- High priority: Bold green with ⬆ (floating up)
- Medium priority: Standard white
- Low priority: Dimmed gray with ⬇ (sinking down)
- Completed: Strikethrough and at bottom (sunk)

**And** color scheme is accessible and clear
**And** Unicode symbols work on all platforms
**And** visual design is polished and professional

### Story 6.3: Ensure Intuitive Command Syntax

As a developer,
I want to use the CLI without reading documentation,
So that I can be productive immediately.

**Acceptance Criteria:**

**Given** I am a new user of Smart Task Vault
**When** I run `smarttask --help`
**Then** all commands are clearly documented
**And** command syntax is intuitive (NFR11)
**And** examples are provided for each command

**And** command names are simple and memorable:
- `add` - Add a task
- `view` - View all tasks
- `complete` - Mark task complete
- `delete` - Delete a task

**And** help text is concise and clear
**And** all commands follow consistent patterns
**And** zero configuration is required (NFR14)
