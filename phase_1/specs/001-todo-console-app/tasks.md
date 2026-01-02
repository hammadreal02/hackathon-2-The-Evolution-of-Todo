# Actionable Tasks: Todo Console App

**Feature**: `001-todo-console-app`
**Status**: Pending
**Generated**: 2026-01-01
**Source**: `specs/001-todo-console-app/plan.md`

## Implementation Strategy
- **MVP**: Phases 1-4 (Setup + Add/View Tasks) to verify core loop.
- **Incremental**: Add features one by one (Update -> Complete -> Delete).
- **Testing**: Unit tests for models/services before UI integration.
- **Strict Separation**: Logic in `services/`, Data in `models/`, I/O in `ui/`.

## Dependencies
- Phase 1 (Setup) -> All other phases
- Phase 2 (Foundational) -> All User Stories
- Phase 3 (US1 Add) -> Phase 4 (US2 View) *View depends on having data to show*
- Phase 3 (US1 Add) -> Phase 5, 6, 7 *All manipulate existing tasks*

---

## Phase 1: Setup
**Goal**: Initialize project structure and environment.

- [ ] T001 Create project directories (`src/models`, `src/services`, `src/ui`, `tests/unit`, `tests/integration`)
- [ ] T002 Create `pyproject.toml` configuration for `uv` and `pytest`
- [ ] T003 Create empty `src/__init__.py` and sub-package `__init__.py` files
- [ ] T004 Create entry point `src/main.py` (placeholder)

## Phase 2: Foundational (Blocking)
**Goal**: Establish the core data model and service skeleton.

- [ ] T005 [P] Create `Task` entity dataclass in `src/models/task.py`
- [ ] T006 [P] Create `TaskService` class skeleton with in-memory list in `src/services/task_service.py`
- [ ] T007 Create `Menu` class skeleton in `src/ui/menu.py`

## Phase 3: User Story 1 - Add a New Task (P1)
**Goal**: Allow users to create tasks.
**Independent Test**: Run app, select Add, verify task exists in memory (debug print or via test).

- [ ] T008 [P] [US1] Create unit test `tests/unit/test_task.py` for Task model instantiation
- [ ] T009 [P] [US1] Create unit test `tests/unit/test_service.py` for `add_task` method
- [ ] T010 [US1] Implement `TaskService.add_task` logic (ID generation, storage) in `src/services/task_service.py`
- [ ] T011 [US1] Implement `Menu.add_task_prompt` to capture user input in `src/ui/menu.py`
- [ ] T012 [US1] Wire up "Add Task" option in main loop in `src/main.py` and `src/ui/menu.py`

## Phase 4: User Story 2 - View All Tasks (P1)
**Goal**: Display tasks to the user.
**Independent Test**: Add 3 tasks, View, verify 3 rows in ASCII table.

- [ ] T013 [P] [US2] Add unit test for `get_all_tasks` in `tests/unit/test_service.py`
- [ ] T014 [US2] Implement `TaskService.get_all_tasks` returning list copy in `src/services/task_service.py`
- [ ] T015 [US2] Implement `Menu.display_tasks` (ASCII table formatting) in `src/ui/menu.py`
- [ ] T016 [US2] Wire up "View Tasks" option in main loop in `src/main.py`

## Phase 5: User Story 3 - Update Task Details (P1)
**Goal**: Edit existing tasks.
**Independent Test**: Update task ID 1 title, View, verify change.

- [ ] T017 [P] [US3] Add unit test for `update_task` in `tests/unit/test_service.py`
- [ ] T018 [US3] Implement `TaskService.update_task` (find by ID, update fields) in `src/services/task_service.py`
- [ ] T019 [US3] Implement `Menu.update_task_prompt` (ask ID, then new fields) in `src/ui/menu.py`
- [ ] T020 [US3] Wire up "Update Task" option in main loop in `src/main.py`

## Phase 6: User Story 4 - Mark Task as Complete (P1)
**Goal**: Complete tasks.
**Independent Test**: Mark ID 1 complete, View, verify status `[x]`.

- [ ] T021 [P] [US4] Add unit test for `complete_task` in `tests/unit/test_service.py`
- [ ] T022 [US4] Implement `TaskService.complete_task` in `src/services/task_service.py`
- [ ] T023 [US4] Implement `Menu.complete_task_prompt` in `src/ui/menu.py`
- [ ] T024 [US4] Wire up "Mark Complete" option in main loop in `src/main.py`

## Phase 7: User Story 5 - Delete a Task (P1)
**Goal**: Remove tasks.
**Independent Test**: Delete ID 1, View, verify ID 1 is gone.

- [ ] T025 [P] [US5] Add unit test for `delete_task` in `tests/unit/test_service.py`
- [ ] T026 [US5] Implement `TaskService.delete_task` in `src/services/task_service.py`
- [ ] T027 [US5] Implement `Menu.delete_task_prompt` in `src/ui/menu.py`
- [ ] T028 [US5] Wire up "Delete Task" option in main loop in `src/main.py`

## Phase 8: User Story 6 - Robust Input Handling (P2)
**Goal**: Prevent crashes on invalid input.
**Independent Test**: Enter "abc" for ID, app should warn and retry.

- [ ] T029 [P] [US6] Create integration test `tests/integration/test_workflow.py` for invalid inputs
- [ ] T030 [US6] Add validation helper methods (e.g., `get_valid_int`) in `src/ui/menu.py`
- [ ] T031 [US6] Update all menu prompts to use validation helpers in `src/ui/menu.py`
- [ ] T032 [US6] Ensure `TaskService` raises appropriate errors (ValueError) and UI catches them in `src/ui/menu.py`

## Phase 9: Polish & Cross-Cutting
**Goal**: Final code quality checks.

- [ ] T033 Run `pytest` and ensure 100% pass rate
- [ ] T034 Add docstrings to all public methods in `src/services/task_service.py` and `src/models/task.py`
- [ ] T035 Add type hints to any missing signatures in `src/`
- [ ] T036 Verify `pyproject.toml` metadata and dependencies
