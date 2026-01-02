# Todo In-Memory Python Console Application Constitution
<!-- Sync Impact Report
Version Change: 1.0.0 (Initial)
Modified Principles: All (Initial set)
Added Sections: Governance
Templates Requiring Updates: None (Standard templates apply)
-->

## Core Principles

### I. Simplicity First
Build the minimal viable product that satisfies basic requirements. Do not overengineer. Focus on the core functionality requested and nothing more.

### II. Spec-Driven Development
Every feature must be specified before implementation using Spec-Kit Plus format (Feature ID, User Story, Acceptance Criteria, Technical Notes, Dependencies, Status). No code is written without a corresponding spec.

### III. Clean Architecture
Maintain strict separation of concerns between models (data), business logic (services), and UI (console interaction). This ensures maintainability and testability.

### IV. Developer Experience
Prioritize clear setup, intuitive commands, and maintainable code. The codebase should be easy to understand and work with for any new developer.

## Key Standards

### Technology Stack
- **Language**: Python 3.13+
- **Package Manager**: UV only
- **Type System**: Type hints required for all functions and methods.
- **Documentation**: Google-style docstrings required for all public functions and classes.
- **Style**: PEP 8 compliance. Snake_case for functions/variables, PascalCase for classes.

### Project Structure
- `/sp.constitution`: This file.
- `/specs`: Specification documents.
- `/src`: Source code (subfolders: `models`, `services`, `ui`).
- `README.md`: Project documentation.
- `GEMINI.md`: Agent rules.

### Git Workflow
- Commit messages must follow the `[SPEC-###] <message>` format.
- One spec per commit cycle.

## Constraints

### Feature Scope
- Exactly 5 basic features: Add, View, Update, Delete, Mark Complete.
- **No Persistence**: In-memory storage only. Data is lost on exit.
- **No Advanced Features**: No priorities, no due dates, no categories, no search.

### Data Structure
- **Tasks**: ID (int), title (str), description (str), completed (bool).
- **IDs**: Sequential integers starting from 1.

## Success Criteria
- All 5 basic features working with proper error handling.
- Complete documentation (README with setup, Gemini.md with workflow).
- All specs in `/specs` folder following Spec-Kit Plus format.
- Code quality verification: type hints, docstrings, PEP 8 compliance.
- Project structure matches the specified layout.
- Git history demonstrates the spec-driven development process.

## Governance

### Amendments
Amendments to this constitution require documentation and approval. Any changes must be reflected in a new version of this file.

### Compliance
All PRs and reviews must verify compliance with these principles. Complexity must be justified.

**Version**: 1.0.0 | **Ratified**: 2026-01-01 | **Last Amended**: 2026-01-01