# Tasks: Simple Streamlit Calculator

**Input**: User-provided actionable tasks
**Prerequisites**: plan.md (required), spec.md (required for user stories)

**Tests**: Tasks include steps to verify functionality, as outlined by the user.

**Organization**: Tasks are grouped into logical sections as provided by the user.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `calculator/` at repository root

## Setup

- [ ] T001 Create the `calculator/` directory
- [ ] T002 Set up the project environment with Python and install Streamlit
- [ ] T003 Create `calculator/requirements.txt` with `streamlit` dependency
- [ ] T004 Create `calculator/README.md`

---

## Function Development

- [ ] T005 [P] Implement `add(a, b)` function in `calculator/app.py`
- [ ] T006 [P] Implement `subtract(a, b)` function in `calculator/app.py`
- [ ] T007 [P] Implement `multiply(a, b)` function in `calculator/app.py`
- [ ] T008 [P] Implement `divide(a, b)` function in `calculator/app.py` (initially without division-by-zero handling)

---

## UI Development

- [ ] T009 Add the title and a brief instruction section in `calculator/app.py`
- [ ] T010 Add two input fields for numbers in `calculator/app.py`
- [ ] T011 Add an operation dropdown in `calculator/app.py`
- [ ] T012 Add a "Calculate" button in `calculator/app.py`
- [ ] T013 Add a visible result/output section in `calculator/app.py`

---

## Validation & Error Handling

- [ ] T014 Ensure `divide(a, b)` gracefully handles division by zero in `calculator/app.py`
- [ ] T015 Validate numeric input values in `calculator/app.py`
- [ ] T016 Show a clean error message for division by zero and invalid/blank inputs in `calculator/app.py`
- [ ] T017 Prevent the app from failing on invalid or blank inputs in `calculator/app.py`

---

## Testing

- [ ] T018 Manually test each arithmetic operation with various numbers
- [ ] T019 Test edge cases and special conditions (negative, decimals, large numbers)
- [ ] T020 Confirm UI behavior and clarity, and adjust spacing/text in `calculator/app.py` for a polished look.
