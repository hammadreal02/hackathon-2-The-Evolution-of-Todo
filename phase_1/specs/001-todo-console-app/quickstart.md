# Quickstart: Todo Console App

**Feature**: `001-todo-console-app`

## Prerequisites
- Python 3.13+
- `uv` package manager installed

## Setup

1. **Clone the repository** (if not already done).
2. **Install dependencies**:
   ```bash
   uv sync
   ```

## Running the Application

To start the console application:

```bash
uv run python -m src.main
```

## Running Tests

To execute the test suite:

```bash
uv run pytest
```

## Usage Guide
Follow the on-screen menu prompts:
1. Enter the number corresponding to the desired action.
2. Follow input prompts for titles, IDs, etc.
3. Select "Exit" to close the application (Note: Data will be lost).
