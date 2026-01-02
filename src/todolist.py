"""
TodoList model for the Todo application.

This module defines the TodoList class which manages a collection of tasks
with visual operations using the Rich library for colorful output.
"""
from typing import List, Optional
from .task import Task


class TodoList:
    """
    Manages a collection of tasks with visual operations.
    
    Attributes:
        tasks (List[Task]): Collection of Task objects
        next_id (int): Next available ID for new tasks (starts at 1)
    """
    
    def __init__(self):
        """
        Initialize a new TodoList instance.
        """
        self.tasks: List[Task] = []
        self.next_id: int = 1
    
    def add_task(self, title: str, description: str) -> Task:
        """
        Creates and adds a new task to the list.
        
        Args:
            title (str): Title of the new task
            description (str): Description of the new task
            
        Returns:
            Task: The newly created task
            
        Raises:
            ValueError: If title is empty or invalid
        """
        if not isinstance(title, str) or not title.strip():
            raise ValueError("Task title must be a non-empty string")
        
        if not isinstance(description, str):
            raise ValueError("Task description must be a string")
        
        task = Task(self.next_id, title.strip(), description)
        self.tasks.append(task)
        self.next_id += 1
        return task
    
    def get_all_tasks(self) -> List[Task]:
        """
        Returns all tasks in the list.
        
        Returns:
            List[Task]: List of all tasks
        """
        return self.tasks.copy()
    
    def get_task_by_id(self, task_id: int) -> Optional[Task]:
        """
        Retrieves a task by its ID.
        
        Args:
            task_id (int): ID of the task to retrieve
            
        Returns:
            Task or None: The task with the given ID, or None if not found
        """
        if not isinstance(task_id, int) or task_id <= 0:
            raise ValueError("Task ID must be a positive integer")
        
        for task in self.tasks:
            if task.id == task_id:
                return task
        return None
    
    def update_task(self, task_id: int, title: Optional[str] = None, description: Optional[str] = None) -> bool:
        """
        Updates a task's details by ID.
        
        Args:
            task_id (int): ID of the task to update
            title (str, optional): New title for the task
            description (str, optional): New description for the task
            
        Returns:
            bool: True if the task was updated, False if not found
        """
        if not isinstance(task_id, int) or task_id <= 0:
            raise ValueError("Task ID must be a positive integer")
        
        if title is not None and (not isinstance(title, str) or not title.strip()):
            raise ValueError("Task title must be a non-empty string")
        
        if description is not None and not isinstance(description, str):
            raise ValueError("Task description must be a string")
        
        task = self.get_task_by_id(task_id)
        if task:
            task.update(title, description)
            return True
        return False
    
    def delete_task(self, task_id: int) -> bool:
        """
        Removes a task by ID.
        
        Args:
            task_id (int): ID of the task to delete
            
        Returns:
            bool: True if the task was deleted, False if not found
        """
        if not isinstance(task_id, int) or task_id <= 0:
            raise ValueError("Task ID must be a positive integer")
        
        for i, task in enumerate(self.tasks):
            if task.id == task_id:
                del self.tasks[i]
                return True
        return False
    
    def toggle_task_status(self, task_id: int) -> bool:
        """
        Toggles the completion status of a task by ID.
        
        Args:
            task_id (int): ID of the task to toggle
            
        Returns:
            bool: True if the task status was toggled, False if not found
        """
        if not isinstance(task_id, int) or task_id <= 0:
            raise ValueError("Task ID must be a positive integer")
        
        task = self.get_task_by_id(task_id)
        if task:
            task.completed = not task.completed
            return True
        return False
    
    def list_tasks(self) -> List[Task]:
        """
        Returns all tasks in the list (alias for get_all_tasks).
        
        Returns:
            List[Task]: List of all tasks
        """
        return self.get_all_tasks()
    
    def is_empty(self) -> bool:
        """
        Checks if the todo list is empty.
        
        Returns:
            bool: True if the list is empty, False otherwise
        """
        return len(self.tasks) == 0