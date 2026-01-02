---
description: "Task list for In-Memory Python Console Todo App implementation"
---

# Tasks: In-Memory Python Console Todo App

**Input**: Design documents from `/specs/001-in-memory-todo-app/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: Test tasks included as specified in the feature requirements.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- Paths shown below assume single project - adjust based on plan.md structure

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [X] T001 Create project structure per implementation plan in src/
- [X] T002 [P] Create src/models/ directory
- [X] T003 [P] Create src/services/ directory
- [X] T004 [P] Create src/cli/ directory
- [X] T005 [P] Create tests/unit/ directory
- [X] T006 [P] Create tests/integration/ directory
- [X] T007 Create requirements.txt file (empty, for future dependencies)
- [X] T008 Create README.md file with project overview

---
## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

Examples of foundational tasks (adjust based on your project):

- [X] T009 Create TodoItem model in src/models/todo.py
- [X] T010 Create TodoList model in src/models/todo.py
- [X] T011 Create TodoService class in src/services/todo_service.py
- [X] T012 Create CLI menu system in src/cli/menu.py
- [X] T013 Create main application entry point in src/main.py
- [X] T014 [P] Create unit tests for TodoItem in tests/unit/test_todo.py
- [X] T015 [P] Create unit tests for TodoService in tests/unit/test_todo_service.py

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---
## Phase 3: User Story 1 - Add Todo Items (Priority: P1) 🎯 MVP

**Goal**: Enable Python learners to add new todo items to their list through a simple command-line interface

**Independent Test**: Can be fully tested by adding a new todo item and verifying it appears in the list of todos. Delivers core value of being able to store tasks for later reference.

### Tests for User Story 1 (OPTIONAL - only if tests requested) ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [X] T016 [P] [US1] Unit test for adding todo with valid title in tests/unit/test_todo.py
- [X] T017 [P] [US1] Unit test for adding todo with empty title raises ValueError in tests/unit/test_todo.py
- [X] T018 [P] [US1] Integration test for CLI add functionality in tests/integration/test_cli.py

### Implementation for User Story 1

- [X] T019 [P] [US1] Implement TodoItem model with id, title, completed, created_at in src/models/todo.py
- [X] T020 [P] [US1] Implement TodoList model with add_item method in src/models/todo.py
- [X] T021 [US1] Implement add_todo method in TodoService class in src/services/todo_service.py
- [X] T022 [US1] Implement add todo functionality in CLI menu system in src/cli/menu.py
- [X] T023 [US1] Add CLI command handling for add todo in src/cli/menu.py
- [X] T024 [US1] Add input validation for todo title in src/cli/menu.py

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---
## Phase 4: User Story 2 - View Todo List (Priority: P1)

**Goal**: Allow Python learners to view all their pending todo items in a clear, readable format

**Independent Test**: Can be fully tested by adding several todo items then viewing the list to confirm all items display correctly. Delivers the primary value of task visibility.

### Tests for User Story 2 (OPTIONAL - only if tests requested) ⚠️

- [X] T025 [P] [US2] Unit test for get_all_todos method in tests/unit/test_todo_service.py
- [X] T026 [P] [US2] Unit test for viewing empty todo list in tests/unit/test_todo_service.py
- [X] T027 [P] [US2] Integration test for CLI view functionality in tests/integration/test_cli.py

### Implementation for User Story 2

- [X] T028 [P] [US2] Implement get_all_items method in TodoList model in src/models/todo.py
- [X] T029 [US2] Implement get_all_todos method in TodoService class in src/services/todo_service.py
- [X] T030 [US2] Implement view todos functionality in CLI menu system in src/cli/menu.py
- [X] T031 [US2] Add CLI command handling for view todos in src/cli/menu.py
- [X] T032 [US2] Format output for readable display of todos in src/cli/menu.py

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---
## Phase 5: User Story 3 - Update and Complete Todo Items (Priority: P2)

**Goal**: Allow Python learners to update or mark their todo items as complete when they finish tasks

**Independent Test**: Can be fully tested by updating or completing an existing todo item and verifying the change persists. Delivers value of task status tracking.

### Tests for User Story 3 (OPTIONAL - only if tests requested) ⚠️

- [X] T033 [P] [US3] Unit test for update_todo method in tests/unit/test_todo_service.py
- [X] T034 [P] [US3] Unit test for mark_todo_complete method in tests/unit/test_todo_service.py
- [X] T035 [P] [US3] Unit test for mark_todo_incomplete method in tests/unit/test_todo_service.py
- [X] T036 [P] [US3] Integration test for CLI update/complete functionality in tests/integration/test_cli.py

### Implementation for User Story 3

- [X] T037 [P] [US3] Implement update_item method in TodoList model in src/models/todo.py
- [X] T038 [P] [US3] Implement mark_complete and mark_incomplete methods in TodoList model in src/models/todo.py
- [X] T039 [US3] Implement update_todo method in TodoService class in src/services/todo_service.py
- [X] T040 [US3] Implement mark_todo_complete method in TodoService class in src/services/todo_service.py
- [X] T041 [US3] Implement mark_todo_incomplete method in TodoService class in src/services/todo_service.py
- [X] T042 [US3] Implement update todo functionality in CLI menu system in src/cli/menu.py
- [X] T043 [US3] Implement complete todo functionality in CLI menu system in src/cli/menu.py
- [X] T044 [US3] Add CLI command handling for update and complete in src/cli/menu.py

**Checkpoint**: At this point, User Stories 1, 2 AND 3 should all work independently

---
## Phase 6: User Story 4 - Delete Todo Items (Priority: P2)

**Goal**: Allow Python learners to remove todo items they no longer need

**Independent Test**: Can be fully tested by deleting an item and verifying it no longer appears in the list. Delivers value of list maintenance and cleanup.

### Tests for User Story 4 (OPTIONAL - only if tests requested) ⚠️

- [X] T045 [P] [US4] Unit test for delete_todo method in tests/unit/test_todo_service.py
- [X] T046 [P] [US4] Unit test for deleting non-existent item returns False in tests/unit/test_todo_service.py
- [X] T047 [P] [US4] Integration test for CLI delete functionality in tests/integration/test_cli.py

### Implementation for User Story 4

- [X] T048 [P] [US4] Implement delete_item method in TodoList model in src/models/todo.py
- [X] T049 [US4] Implement delete_todo method in TodoService class in src/services/todo_service.py
- [X] T050 [US4] Implement delete todo functionality in CLI menu system in src/cli/menu.py
- [X] T051 [US4] Add CLI command handling for delete todo in src/cli/menu.py
- [X] T052 [US4] Add error handling for invalid item IDs in src/cli/menu.py

**Checkpoint**: At this point, User Stories 1, 2, 3 AND 4 should all work independently

---
## Phase 7: User Story 5 - Interactive Console Experience (Priority: P3)

**Goal**: Provide an intuitive command-line interface that guides users through todo management operations with clear prompts and feedback

**Independent Test**: Can be fully tested by navigating through all available commands and verifying clear prompts and feedback. Delivers value of good user experience for learning.

### Tests for User Story 5 (OPTIONAL - only if tests requested) ⚠️

- [X] T053 [P] [US5] Unit test for CLI menu display in tests/integration/test_cli.py
- [X] T054 [P] [US5] Unit test for invalid command handling in tests/integration/test_cli.py
- [X] T055 [P] [US5] Integration test for full CLI workflow in tests/integration/test_cli.py

### Implementation for User Story 5

- [X] T056 [P] [US5] Implement main menu display in src/cli/menu.py
- [X] T057 [US5] Implement command parsing and routing in src/cli/menu.py
- [X] T058 [US5] Implement error handling for invalid commands in src/cli/menu.py
- [X] T059 [US5] Add helpful error messages for invalid operations in src/cli/menu.py
- [X] T060 [US5] Implement main application loop in src/main.py
- [X] T061 [US5] Connect all CLI functions to main application in src/main.py

**Checkpoint**: All user stories should now be independently functional

---
## Phase 8: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [X] T062 [P] Add comprehensive docstrings to all classes and methods in src/models/todo.py
- [X] T063 [P] Add comprehensive docstrings to all classes and methods in src/services/todo_service.py
- [X] T064 [P] Add comprehensive docstrings to all functions in src/cli/menu.py
- [X] T065 Add input validation for edge cases (empty titles, very long titles) in src/models/todo.py
- [X] T066 Add handling for special characters in todo titles in src/models/todo.py
- [X] T067 Add error handling for all edge cases in src/services/todo_service.py
- [X] T068 [P] Add additional unit tests for edge cases in tests/unit/test_todo.py
- [X] T069 [P] Add additional unit tests for edge cases in tests/unit/test_todo_service.py
- [X] T070 Update README.md with usage instructions in README.md
- [X] T071 Run quickstart.md validation to ensure all functionality works as expected

---
## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3)
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P1)**: Can start after Foundational (Phase 2) - May integrate with US1 but should be independently testable
- **User Story 3 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable
- **User Story 4 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1/US2/US3 but should be independently testable
- **User Story 5 (P3)**: Can start after Foundational (Phase 2) - Integrates with all previous stories

### Within Each User Story

- Tests (if included) MUST be written and FAIL before implementation
- Models before services
- Services before endpoints/cli
- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- All tests for a user story marked [P] can run in parallel
- Models within a story marked [P] can run in parallel
- Different user stories can be worked on in parallel by different team members

---
## Parallel Example: User Story 1

```bash
# Launch all tests for User Story 1 together (if tests requested):
Task: "Unit test for adding todo with valid title in tests/unit/test_todo.py"
Task: "Unit test for adding todo with empty title raises ValueError in tests/unit/test_todo.py"
Task: "Integration test for CLI add functionality in tests/integration/test_cli.py"

# Launch all models for User Story 1 together:
Task: "Implement TodoItem model with id, title, completed, created_at in src/models/todo.py"
Task: "Implement TodoList model with add_item method in src/models/todo.py"
```

---
## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: Test User Story 1 independently
5. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deploy/Demo (MVP!)
3. Add User Story 2 → Test independently → Deploy/Demo
4. Add User Story 3 → Test independently → Deploy/Demo
5. Add User Story 4 → Test independently → Deploy/Demo
6. Add User Story 5 → Test independently → Deploy/Demo
7. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 3
   - Developer D: User Story 4
   - Developer E: User Story 5
3. Stories complete and integrate independently

---
## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Verify tests fail before implementing
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence