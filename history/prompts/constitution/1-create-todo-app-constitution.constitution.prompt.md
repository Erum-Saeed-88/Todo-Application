---
id: 1
title: Create-Todo-App-Constitution
stage: constitution
date: 2026-01-02
surface: agent
model: Qwen
feature: todo-app
branch: main
user: user
command: /sp.constitution
labels: [constitution, todo-app, spec]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
 - .specify/memory/constitution.md
tests:
 - null
---

## Prompt

```text
$ARGUMENTS
```

You **MUST** consider the user input before proceeding (if not empty).

## Outline

You are updating the project constitution at `.specify/memory/constitution.md`. This file is a TEMPLATE containing placeholder tokens in square brackets (e.g. `[PROJECT_NAME]`, `[PRINCIPLE_1_NAME]`). Your job is to (a) collect/derive concrete values, (b) fill the template precisely, and (c) propagate any amendments across dependent artifacts.

Follow this execution flow:

1. Load the existing constitution template at `.specify/memory/constitution.md`.
   - Identify every placeholder token of the form `[ALL_CAPS_IDENTIFIER]`.
   **IMPORTANT**: The user might require less or more principles than the ones used in the template. If a number is specified, respect that - follow the general template. You will update the doc accordingly.

2. Collect/derive values for placeholders:
   - If user input (conversation) supplies a value, use it.
   - Otherwise infer from existing repo context (README, docs, prior constitution versions if embedded).
   - For governance dates: `RATIFICATION_DATE` is the original adoption date (if unknown ask or mark TODO), `LAST_AMENDED_DATE` is today if changes are made, otherwise keep previous.
   - `CONSTITUTION_VERSION` must increment according to semantic versioning rules:
     - MAJOR: Backward incompatible governance/principle removals or redefinitions.
     - MINOR: New principle/section added or materially expanded guidance.
     - PATCH: Clarifications, wording, typo fixes, non-semantic refinements.
   - If version bump type ambiguous, propose reasoning before finalizing.

3. Draft the updated constitution content:
   - Replace every placeholder with concrete text (no bracketed tokens left except intentionally retained template slots that the project has chosen not to define yet—explicitly justify any left).
   - Preserve heading hierarchy and comments can be removed once replaced unless they still add clarifying guidance.
   - Ensure each Principle section: succinct name line, paragraph (or bullet list) capturing non‑negotiable rules, explicit rationale if not obvious.
   - Ensure Governance section lists amendment procedure, versioning policy, and compliance review expectations.

4. Consistency propagation checklist (convert prior checklist into active validations):
   - Read `.specify/templates/plan-template.md` and ensure any "Constitution Check" or rules align with updated principles.
   - Read `.specify/templates/spec-template.md` for scope/requirements alignment—update if constitution adds/removes mandatory sections or constraints.
   - Read `.specify/templates/tasks-template.md` and ensure task categorization reflects new or removed principle-driven task types (e.g., observability, versioning, testing discipline).
   - Read each command file in `.specify/templates/commands/*.md` (including this one) to verify no outdated references (agent-specific names like CLAUDE only) remain when generic guidance is required.
   - Read any runtime guidance docs (e.g., `README.md`, `docs/quickstart.md`, or agent-specific guidance files if present). Update references to principles changed.

5. Produce a Sync Impact Report (prepend as an HTML comment at top of the constitution file after update):
   - Version change: old → new
   - List of modified principles (old title → new title if renamed)
   - Added sections
   - Removed sections
   - Templates requiring updates (✅ updated / ⚠ pending) with file paths
   - Follow-up TODOs if any placeholders intentionally deferred.

6. Validation before final output:
   - No remaining unexplained bracket tokens.
   - Version line matches report.
   - Dates ISO format YYYY-MM-DD.
   - Principles are declarative, testable, and free of vague language ("should" → replace with MUST/SHOULD rationale where appropriate).

7. Write the completed constitution back to `.specify/memory/constitution.md` (overwrite).

8. Output a final summary to the user with:
   - New version and bump rationale.
   - Any files flagged for manual follow-up.
   - Suggested commit message (e.g., `docs: amend constitution to vX.Y.Z (principle additions + governance update)`).

Formatting & Style Requirements:

- Use Markdown headings exactly as in the template (do not demote/promote levels).
- Wrap long rationale lines to keep readability (<100 chars ideally) but do not hard enforce with awkward breaks.
- Keep a single blank line between sections.
- Avoid trailing whitespace.

If the user supplies partial updates (e.g., only one principle revision), still perform validation and version decision steps.

If critical info missing (e.g., ratification date truly unknown), insert `TODO(<FIELD_NAME>): explanation` and include in the Sync Impact Report under deferred items.

Do not create a new template; always operate on the existing `.specify/memory/constitution.md` file.

---

As the main request completes, you MUST create and complete a PHR (Prompt History Record) using agent‑native tools when possible.

1) Determine Stage
   - Stage: constitution | spec | plan | tasks | red | green | refactor | explainer | misc | general

2) Generate Title and Determine Routing:
   - Generate Title: 3–7 words (slug for filename)
   - Route is automatically determined by stage:
     - `constitution` → `history/prompts/constitution/`
     - Feature stages → `history/prompts/<feature-name>/` (spec, plan, tasks, red, green, refactor, explainer, misc)
     - `general` → `history/prompts/general/`

3) Create and Fill PHR (Shell first; fallback agent‑native)
   - Run: `.specify/scripts/bash/create-phr.sh --title "<title>" --stage <stage> [--feature <name>] --json`
   - Open the file and fill remaining placeholders (YAML + body), embedding full PROMPT_TEXT (verbatim) and concise RESPONSE_TEXT.
   - If the script fails:
     - Read `.specify/templates/phr-template.prompt.md` (or `templates/…`)
     - Allocate an ID; compute the output path based on stage from step 2; write the file
     - Fill placeholders and embed full PROMPT_TEXT and concise RESPONSE_TEXT

4) Validate + report
   - No unresolved placeholders; path under `history/prompts/` and matches stage; stage/title/date coherent; print ID + path + stage + title.
   - On failure: warn, don't block. Skip only for `/sp.phr`.


/sp.constitution # Project Constitution

## Project Name
The Evolution of Todo - Phase I: Todo In-Memory Python Console App

## Project Overview
This project implements a basic command-line todo application in Python. Tasks are stored **in-memory only** (no file or database persistence), and data is lost when the program exits. This phase focuses on building a solid MVP with essential features using a strict spec-driven, agentic development workflow.

The goal is to demonstrate high-quality AI-assisted development for a hackathon, emphasizing process transparency, clean code, and full reliance on AI for implementation.

## Guiding Principles
- **No Manual Coding**: All source code must be generated exclusively by Qwen (or equivalent AI coding agent). Human developers may only write/edit specifications, plans, prompts, and review outputs.
- **Spec-Driven Development**: Specifications are the single source of truth. All changes must flow from updated specs through the Agentic Dev Stack workflow (spec → plan → tasks → implement).
- **Transparency and Reproducibility**: Every iteration of specs, plans, prompts, and AI interactions must be preserved for review.
- **Clean Code First**: Prioritize readability, modularity, PEP 8 compliance, type hints, meaningful names, and robust error handling.
- **Minimalism**: Implement only the required features. No extras like persistence, priorities, due dates, or GUI unless specified in future phases.
- **Tool Fidelity**: Use Spec-Kit Plus for spec management and versioning; use Qwen as the primary code generation agent.

## Core Requirements
The application must support exactly these **5 basic features**:

1. **Add Task** — Create a new task with a title and description. Auto-assign a unique incremental ID.
2. **View Tasks** — List all tasks showing: ID, title, description, and completion status (e.g., [ ] for incomplete, [x] for complete).
3. **Update Task** — Modify title or description of an existing task by ID.
4. **Delete Task** — Remove a task by ID.
5. **Mark as Complete/Incomplete** — Toggle completion status by ID.

The app runs as an interactive console loop, accepting user commands until exit. It handles invalid inputs gracefully with clear error messages.

## High-Level Architecture Constraints
- **Language & Version**: Python 3.13+.
- **Package Management**: Use UV for virtual environments and dependencies.
- **Dependencies**: Pure Python only — no external libraries beyond the stack (Spec-Kit Plus if needed).
- **Structure**:
  - Suggested classes: `Task` (id, title, description, completed) and `TodoList` (manages collection and operations).
  - Main entry point: Interactive loop in `src/main.py`.
  - Modular: Separate files for core logic if it improves readability.
- **Storage**: In-memory list or dict only.
- **User Interface**: Simple text-based prompts and outputs. Use status indicators like `[ ]` / `[x]`.

## Development Workflow (Agentic Dev Stack)
1. Write/refine specification using Spec-Kit Plus templates.
2. Generate technical plan from spec.
3. Break plan into small, atomic tasks.
4. Implement each task via Qwen prompts.
5. Review, test manually, and iterate by updating specs if needed.
6. Version all specs in `/specs_history/` folder.
7. Document Qwen usage and prompt iterations in `QWEN.md`.

## Repository Structure

## Response snapshot

I have successfully updated the project constitution based on the provided information about the Todo application project. Here's the summary:

**New Version**: 1.0.0 (initial version)
**Bump Rationale**: This is the initial creation of the constitution for the Todo application project, establishing the foundational principles and governance structure.

**Changes Made**:
- Project name: "The Evolution of Todo - Phase I: Todo In-Memory Python Console App"
- Six core principles defined: No Manual Coding, Spec-Driven Development, Transparency and Reproducibility, Clean Code First, Minimalism, and Tool Fidelity
- Core Requirements section outlining the 5 basic features
- Development Workflow section describing the Agentic Dev Stack process
- Governance section with compliance rules

**Files Flagged for Manual Follow-up**: None required
- The dependent templates (plan-template.md, spec-template.md, tasks-template.md) are generic enough to work with the new constitution without modifications

**Suggested Commit Message**: `docs: create constitution for Todo app project v1.0.0`

The constitution file has been updated at `.specify/memory/constitution.md` and includes an HTML comment at the top with the Sync Impact Report as required.

## Outcome

- ✅ Impact: Created initial project constitution with 6 core principles and governance structure
- 🧪 Tests: No tests required for this documentation task
- 📁 Files: Updated .specify/memory/constitution.md with project-specific content
- 🔁 Next prompts: Ready to proceed with feature specification based on this constitution
- 🧠 Reflection: The constitution properly establishes the foundation for the agentic development workflow

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): N/A
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): Begin feature specification phase