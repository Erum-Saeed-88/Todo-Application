"""
Task model for the Todo application.

This module defines the Task class which represents a single todo item
with visual attributes using the Rich library for colorful output.
"""
from typing import Union


class Task:
    """
    Represents a single todo item with visual attributes.
    
    Attributes:
        id (int): Unique identifier (auto-incremented)
        title (str): Task title
        description (str): Detailed task description
        completed (bool): Completion status (True for complete, False for incomplete)
    """
    
    def __init__(self, task_id: int, title: str, description: str, completed: bool = False):
        """
        Initialize a new Task instance.
        
        Args:
            task_id (int): Unique identifier for the task
            title (str): Title of the task
            description (str): Detailed description of the task
            completed (bool): Completion status (default: False)
        """
        if not isinstance(task_id, int) or task_id <= 0:
            raise ValueError("Task ID must be a positive integer")
        
        if not isinstance(title, str) or not title.strip():
            raise ValueError("Task title must be a non-empty string")
        
        if not isinstance(description, str):
            raise ValueError("Task description must be a string")
        
        if not isinstance(completed, bool):
            raise ValueError("Task completion status must be a boolean")
        
        self.id = task_id
        self.title = title.strip()
        self.description = description
        self.completed = completed
    
    def __str__(self) -> str:
        """
        Return a string representation of the task.
        
        Returns:
            str: String representation of the task
        """
        status = "✅" if self.completed else "⬜"
        return f"[{status}] {self.id}: {self.title} - {self.description}"
    
    def __repr__(self) -> str:
        """
        Return a detailed string representation of the task.
        
        Returns:
            str: Detailed string representation of the task
        """
        return f"Task(id={self.id}, title='{self.title}', description='{self.description}', completed={self.completed})"
    
    def to_dict(self) -> dict:
        """
        Convert the task to a dictionary representation.
        
        Returns:
            dict: Dictionary representation of the task
        """
        return {
            'id': self.id,
            'title': self.title,
            'description': self.description,
            'completed': self.completed
        }
    
    def update(self, title: Union[str, None] = None, description: Union[str, None] = None) -> None:
        """
        Update the task with new title and/or description.
        
        Args:
            title (str, optional): New title for the task
            description (str, optional): New description for the task
        """
        if title is not None:
            if not isinstance(title, str) or not title.strip():
                raise ValueError("Task title must be a non-empty string")
            self.title = title.strip()
        
        if description is not None:
            if not isinstance(description, str):
                raise ValueError("Task description must be a string")
            self.description = description