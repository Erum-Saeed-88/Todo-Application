# Quickstart Guide: Visual Polish Enhancement for Todo App

## Setup

1. Ensure Python 3.13+ is installed
2. Install UV package manager if not already installed
3. Clone the repository
4. Navigate to the project directory
5. Run the following commands:

```bash
uv venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
uv pip install rich
```

## Running the Application

```bash
python src/main.py
```

## Available Commands

- `add "title" "description"` - Add a new task
- `list` - View all tasks with colorful indicators
- `update <id> "new title" "new description"` - Update a task
- `delete <id>` - Delete a task
- `complete <id>` - Mark task as complete
- `incomplete <id>` - Mark task as incomplete
- `exit` - Exit the application

## Example Usage

```
>>> add "Buy groceries" "Milk, bread, eggs"
✅ Task added: Buy groceries

>>> list
ID  Status  Title            Description
──  ──────  ──────────────   ──────────────────
1   ⬜       Buy groceries    Milk, bread, eggs

>>> complete 1
✅ Task marked as complete: Buy groceries

>>> list
ID  Status  Title            Description
──  ──────  ──────────────   ──────────────────
1   ✅       Buy groceries    Milk, bread, eggs

>>> exit
```

## Troubleshooting

- If emojis don't display correctly, ensure your terminal supports UTF-8
- If colors don't appear, check that your terminal supports ANSI color codes
- For any errors, the application will display a styled error message without showing tracebacks