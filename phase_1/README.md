# Hackathon 2: The Evolution of Todo App

A simple, in-memory To-Do list console application built with Python. This project was developed following Spec-Driven Development (SDD) principles, demonstrating a structured approach to building functional software from detailed specifications.

## Features

This application provides the core functionality expected from a basic To-Do list manager:

*   **Add Tasks:** Create new tasks with a title (required) and an optional description. Each task is assigned a unique, auto-incrementing ID.
*   **View Tasks:** Display a list of all tasks, showing their unique ID, title, and completion status.
*   **Update Tasks:** Modify the title or description of an existing task using its ID. Partial updates are supported.
*   **Mark Tasks Complete:** Change the status of a task to 'completed' using its ID.
*   **Delete Tasks:** Remove unwanted tasks from the list using their ID.
*   **Robust Input Handling:** The application gracefully handles invalid user inputs, providing clear error messages and preventing crashes.

## Key Technologies

*   **Python:** The primary programming language used for the console application.
*   **In-Memory Storage:** All tasks are stored in memory and are not persistent across application restarts. This simplifies the application's scope and focuses on core logic.
*   **Spec-Driven Development (SDD):** The project's development followed a rigorous SDD workflow, ensuring that implementation aligns closely with predefined specifications and user scenarios.

## Setup and Installation

To get the project up and running on your local machine, follow these steps:

### Prerequisites

*   **Python 3.x:** Ensure you have Python installed.
*   **uv (Optional but Recommended):** A fast Python package installer and resolver. You can install it via `pip install uv`. If not using `uv`, `pip` can be used.
*   **gh CLI (Optional):** GitHub CLI is used for repository operations.

### Clone the Repository

```bash
git clone https://github.com/hammadreal02/hackathon-2-The-Evolution-of-Todo.git
cd hackathon-2-The-Evolution-of-Todo/phase_1
```

### Set up Virtual Environment and Install Dependencies

Using `uv`:

```bash
uv venv
source .venv/Scripts/activate  # On Windows
# source .venv/bin/activate  # On macOS/Linux
uv pip install -r requirements.txt
```

Using `pip`:

```bash
python -m venv .venv
source .venv/Scripts/activate  # On Windows
# source .venv/bin/activate  # On macOS/Linux
pip install -r requirements.txt
```

## How to Run the Application

Once the dependencies are installed and your virtual environment is active, you can run the application from the `phase_1` directory:

```bash
python src/main.py
```

## Usage

Upon running the application, you will be presented with a main menu. Follow the on-screen prompts to interact with the To-Do list:

```
==== To-Do Application Menu ====
1. Add Task
2. View Tasks
3. Update Task
4. Mark Task Complete
5. Delete Task
6. Exit
==============================
Enter your choice: 
```

## Testing

The project includes unit and integration tests to ensure functionality and stability.

To run the tests:

```bash
# Make sure your virtual environment is active
pytest
```

## Project Structure

*   `src/`: Contains the main application logic, including models, services, and UI components.
*   `tests/`: Houses unit and integration tests for the application.
*   `specs/`: Stores detailed specifications, user stories, and requirements for the project features.
*   `history/`: Contains Prompt History Records (PHRs) and Architectural Decision Records (ADRs) related to the development process.
*   `.gemini/`, `.specify/`: Configuration and scripts related to the Gemini CLI and Spec-Driven Development workflow.
