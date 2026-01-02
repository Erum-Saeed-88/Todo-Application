# Data Model: Visual Polish Enhancement for Todo App

## Entities

### Task
Represents a single todo item with visual attributes

**Attributes**:
- `id`: int - Unique identifier (auto-incremented)
- `title`: str - Task title/description
- `description`: str - Detailed task description
- `completed`: bool - Completion status (True for complete, False for incomplete)

**Validation rules**:
- `id` must be a positive integer
- `title` must not be empty
- `completed` must be boolean

**State transitions**:
- `incomplete` → `complete` (when marked as complete)
- `complete` → `incomplete` (when marked as incomplete)

### TodoList
Manages a collection of tasks with visual operations

**Attributes**:
- `tasks`: List[Task] - Collection of Task objects
- `next_id`: int - Next available ID for new tasks (starts at 1)

**Operations**:
- `add_task(title: str, description: str) -> Task` - Creates and adds a new task
- `get_all_tasks() -> List[Task]` - Returns all tasks
- `get_task_by_id(task_id: int) -> Optional[Task]` - Retrieves task by ID
- `update_task(task_id: int, title: Optional[str], description: Optional[str]) -> bool` - Updates task details
- `delete_task(task_id: int) -> bool` - Removes task by ID
- `toggle_task_status(task_id: int) -> bool` - Toggles completion status

**Validation rules**:
- Task IDs must exist when performing operations
- Task titles must not be empty when updating