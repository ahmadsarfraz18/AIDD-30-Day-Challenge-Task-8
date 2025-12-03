<!--
Sync Impact Report:
- Version change: 1.0.0 → 1.0.1
- Modified Principles:
  - Principle I: Correctness → Core Operations
  - Principle II: Simplicity → User Interface Simplicity
  - Principle III: Testability → Dedicated Functions
  - Principle IV: Usability → No Advanced Features (new principle)
  - Principle V: Essential Error Handling (new principle)
- Sections Added: None
- Sections Removed: None
- Templates Verified (no changes needed):
  - ✅ .specify/templates/plan-template.md
  - ✅ .specify/templates/spec-template.md
  - ✅ .specify/templates/tasks-template.md
  - ✅ GEMINI.md
  - ✅ CLAUDE.md
- Follow-up TODOs: None
-->
# Simple Calculator Constitution

## Core Principles

### I. Core Operations
Only core arithmetic operations (addition, subtraction, multiplication, division) are permitted. All operations must adhere to standard mathematical rules.

### II. User Interface Simplicity
The user interface MUST be clean, minimal, and easy for users to understand. Unnecessary design elements or complex layouts are to be avoided.

### III. Dedicated Functions
Each arithmetic operation (addition, subtraction, multiplication, division) MUST be handled by a simple, dedicated function.

### IV. No Advanced Features
Advanced or extra features, including but not limited to history, scientific operations, themes, or memory storage, are explicitly disallowed.

### V. Essential Error Handling
Error handling is limited to essential cases, specifically division by zero and invalid input types. Other non-critical error scenarios should not be explicitly handled.

## Governance
This Constitution is the guiding document for the project. All development, code reviews, and architectural decisions must align with these principles. Amendments to this constitution require team consensus, documentation of the change, and a version increment.

**Version**: 1.0.1 | **Ratified**: 2025-12-02 | **Last Amended**: 2025-12-03