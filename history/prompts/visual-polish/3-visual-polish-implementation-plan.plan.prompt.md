---
id: 3
title: Visual-Polish-Implementation-Plan
stage: plan
date: 2026-01-02
surface: agent
model: Qwen
feature: visual-polish
branch: 001-visual-polish
user: user
command: /sp.plan
labels: [plan, visual-polish, todo-app]
links:
  spec: specs/001-visual-polish/spec.md
  ticket: null
  adr: null
  pr: null
files:
 - specs/001-visual-polish/plan.md
 - specs/001-visual-polish/research.md
 - specs/001-visual-polish/data-model.md
 - specs/001-visual-polish/quickstart.md
 - specs/001-visual-polish/contracts/task-api.md
tests:
 - null
---

## Prompt

```text
$ARGUMENTS
```

You **MUST** consider the user input before proceeding (if not empty).

## Outline

1. **Setup**: Run `.specify/scripts/powershell/setup-plan.ps1 -Json` from repo root and parse JSON for FEATURE_SPEC, IMPL_PLAN, SPECS_DIR, BRANCH. For single quotes in args like "I'm Groot", use escape syntax: e.g 'I'\''m Groot' (or double-quote if possible: "I'm Groot").

2. **Load context**: Read FEATURE_SPEC and `.specify/memory/constitution.md`. Load IMPL_PLAN template (already copied).

3. **Execute plan workflow**: Follow the structure in IMPL_PLAN template to:
   - Fill Technical Context (mark unknowns as "NEEDS CLARIFICATION")
   - Fill Constitution Check section from constitution
   - Evaluate gates (ERROR if violations unjustified)
   - Phase 0: Generate research.md (resolve all NEEDS CLARIFICATION)
   - Phase 1: Generate data-model.md, contracts/, quickstart.md
   - Phase 1: Update agent context by running the agent script
   - Re-evaluate Constitution Check post-design

4. **Stop and report**: Command ends after Phase 2 planning. Report branch, IMPL_PLAN path, and generated artifacts.

## Phases

### Phase 0: Outline & Research

1. **Extract unknowns from Technical Context** above:
   - For each NEEDS CLARIFICATION → research task
   - For each dependency → best practices task
   - For each integration → patterns task

2. **Generate and dispatch research agents**:

   ```text
   For each unknown in Technical Context:
     Task: "Research {unknown} for {feature context}"
   For each technology choice:
     Task: "Find best practices for {tech} in {domain}"
   ```

3. **Consolidate findings** in `research.md` using format:
   - Decision: [what was chosen]
   - Rationale: [why chosen]
   - Alternatives considered: [what else evaluated]

**Output**: research.md with all NEEDS CLARIFICATION resolved

### Phase 1: Design & Contracts

**Prerequisites:** `research.md` complete

1. **Extract entities from feature spec** → `data-model.md`:
   - Entity name, fields, relationships
   - Validation rules from requirements
   - State transitions if applicable

2. **Generate API contracts** from functional requirements:
   - For each user action → endpoint
   - Use standard REST/GraphQL patterns
   - Output OpenAPI/GraphQL schema to `/contracts/`

3. **Agent context update**:
   - Run `.specify/scripts/powershell/update-agent-context.ps1 -AgentType qwen`
   - These scripts detect which AI agent is in use
   - Update the appropriate agent-specific context file
   - Add only new technology from current plan
   - Preserve manual additions between markers

**Output**: data-model.md, /contracts/*, quickstart.md, agent-specific file

## Key rules

- Use absolute paths
- ERROR on gate failures or unresolved clarifications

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


/sp.plan Project: The Evolution of Todo - Phase I (In-Memory Colourful Console Todo App)
Input: Latest specification from specs_history/ (visual enhancement with Rich library, emojis, colours) + constitution.md
Generate a detailed technical implementation plan strictly aligned with the constitution and spec.
Key Rules:

No manual coding allowed — plan must enable clean Qwen code generation in next steps.
Dependency: Only add "rich" (for colours, emojis, tables, styled output).
In-memory only, Python 3.13+, UV-managed.
Clean, modular code with type hints, docstrings, error handling.

Plan Structure (use these exact sections in Markdown):

Project Setup & Dependencies
UV commands for setup
pyproject.toml or requirements (include rich)

File Structure
Exact files and folders in /src/
e.g., src/task.py, src/todolist.py, src/main.py, etc.

Core Components Breakdown
Task class: attributes, methods, representation
TodoList class: attributes, all operation methods (add, list, update, delete, toggle)
Rich integration strategy (Console, styles, emojis, Table for listing)

User Interface Flow
Main loop design (command parsing or menu)
Command handling logic
Styled prompts, success/error messages with colours + emojis

Implementation Tasks
Break into 6–10 small, atomic, sequential tasks suitable for Qwen implementation
Each task: clear title, description, expected files/output, success criteria
Order: setup → models → core logic → UI → polish

Testing & Edge Cases
Key scenarios to verify manually
Expected output examples (e.g., colourful task list with ✅ ⬜)

Next Steps
How to proceed to /tasks and implementation


Output: Complete Markdown plan file (save as plans/001_visual_plan.md or similar). Make it precise, actionable, and detailed enough for flawless Qwen code generation. No extra features beyond spec.

## Response snapshot

I have successfully created a detailed technical implementation plan for the visual polish enhancement of the Todo application. Here's what was completed:

1. Created the implementation plan (plan.md) with all required sections
2. Generated research.md with decisions on Rich library integration and other key choices
3. Created data-model.md defining the Task and TodoList entities
4. Created quickstart.md with setup and usage instructions
5. Created API contracts in the contracts/ directory
6. Updated the agent context with the new technology stack
7. All work follows the constitution requirements (no manual coding, clean code, etc.)

The plan is now ready for the next phase where it will be broken down into specific implementation tasks.

## Outcome

- ✅ Impact: Created comprehensive technical plan for visual polish enhancement with Rich library integration
- 🧪 Tests: Manual testing guidelines documented in acceptance_tests.md
- 📁 Files: Created plan.md, research.md, data-model.md, quickstart.md, and contracts/task-api.md
- 🔁 Next prompts: Ready to proceed with task breakdown using /sp.tasks
- 🧠 Reflection: The plan follows constitution guidelines and is detailed enough for clean Qwen code generation

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): N/A
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): Begin task breakdown phase