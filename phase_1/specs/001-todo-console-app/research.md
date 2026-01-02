# Research & Decisions: Todo Console App

**Feature**: `001-todo-console-app`
**Date**: 2026-01-01

## Key Technical Decisions

### 1. Storage Mechanism
- **Decision**: Use Python's built-in `list` to store `Task` objects.
- **Rationale**: The requirements explicitly state "In-memory storage only" and "Data is lost on exit". A list is the simplest data structure that maintains insertion order and allows easy iteration, which fits the "View All Tasks" requirement.
- **Alternatives Considered**:
  - **SQLite/File**: Rejected due to "No Persistence" constraint.
  - **Dictionary**: Rejected because while efficient for ID lookups, preserving order for display is slightly less direct than a list (though Python 3.7+ dicts are ordered), and we need to iterate often. A list is sufficient for the small scale.

### 2. User Interface Pattern
- **Decision**: Infinite `while` loop with a menu display and `input()` capture.
- **Rationale**: Standard pattern for console applications. It meets the requirement for a "menu-driven" interface and allows the user to perform multiple operations in one session.
- **Alternatives Considered**:
  - **Command-line arguments (argparse)**: Rejected because the requirements imply an interactive session ("System MUST provide a main menu").

### 3. ID Generation strategy
- **Decision**: Global counter variable `current_id` initialized to 0, incremented before each new task creation.
- **Rationale**: Simple, thread-safe (not that we need it), and strictly satisfies the "Sequential integers starting from 1" requirement.
- **Alternatives Considered**:
  - **UUID**: Rejected (requirements specify integers).
  - **`len(tasks) + 1`**: Rejected because deleting a task would cause ID reuse or collisions.

### 4. Package Management
- **Decision**: `uv`
- **Rationale**: Strictly mandated by the Constitution.
- **Alternatives Considered**: `pip`, `poetry` (Rejected due to mandate).

## Unknowns & Clarifications
*All unknowns from the plan phase have been resolved via the Constitution and Spec.*
