# Tasks: Streamlit Calculator

**Input**: Design documents from `/specs/2-streamlit-calculator/`
**Prerequisites**: plan.md (required), spec.md (required for user stories)

**Tests**: The tests are included as requested by the plan and spec.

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

- [ ] T001 Create `requirements.txt` with `streamlit` and `pytest` at the repository root.
- [ ] T002 Create `app.py` at the repository root.
- [ ] T003 Create `tests/` directory at the repository root.
- [ ] T004 Create `tests/test_app.py` for unit and integration tests.

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [ ] T005 Implement basic arithmetic functions (add, subtract, multiply, divide) in `app.py`.

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Perform Basic Arithmetic (Priority: P1) 🎯 MVP

**Goal**: User can perform all four basic arithmetic operations with correct results and handle division by zero.

**Independent Test**: Input two numbers, select an operation, click "Calculate", and verify correct result or error message is displayed.

### Tests for User Story 1

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [ ] T006 [P] [US1] Write unit tests for arithmetic functions in `tests/test_app.py`.

### Implementation for User Story 1

- [ ] T007 [US1] Implement Streamlit UI: two number inputs in `app.py`.
- [ ] T008 [US1] Implement Streamlit UI: operation dropdown in `app.py`.
- [ ] T009 [US1] Implement Streamlit UI: "Calculate" button in `app.py`.
- [ ] T010 [US1] Integrate arithmetic functions with UI and display result in `app.py`.
- [ ] T011 [US1] Implement division by zero error handling in `app.py`.
- [ ] T012 [P] [US1] Write integration tests for the Streamlit UI in `tests/test_app.py`.

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Final Phase: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [ ] T013 Code cleanup and refactoring in `app.py` and `tests/test_app.py`.
- [ ] T014 Review UI for cleanliness in `app.py`.
- [ ] T015 Run all tests and ensure all functional and non-functional requirements are met.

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

### Within Each User Story

- Tests (if included) MUST be written and FAIL before implementation
- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All tests for a user story marked [P] can run in parallel
- Different user stories can be worked on in parallel by different team members

---

## Parallel Example: User Story 1

```bash
# Launch all tests for User Story 1 together (if tests requested):
Task: "Write unit tests for arithmetic functions in tests/test_app.py"
Task: "Write integration tests for the Streamlit UI in tests/test_app.py"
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

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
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