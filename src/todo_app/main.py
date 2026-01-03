"""
Main application file for the Todo application with Rich integration.

This module implements the main application loop with colorful UI/menu
using the Rich library for visual enhancements.
"""
from typing import Optional
import sys
from rich.console import Console
from rich.table import Table
from rich.prompt import Prompt
from rich import print
from rich.panel import Panel
from todo_app.todolist import TodoList


class TodoApp:
    """
    Main application class for the Todo application with Rich integration.
    """

    def __init__(self):
        """
        Initialize the Todo application.
        """
        self.console = Console()
        self.todo_list = TodoList()
        self.running = True

    def display_welcome(self):
        """
        Display a colorful welcome message when the application starts.
        """
        self.console.print(Panel("[bold blue]📝 Welcome to the Colorful Todo App! 📝[/bold blue]", expand=False))
        self.console.print("[green]Type 'help' for available commands.[/green]\n")

    def display_menu(self):
        """
        Display a colorful main menu with emoji icons for each command.
        """
        self.console.print("\n[bold yellow]📋 Available Commands:[/bold yellow]")
        self.console.print("[cyan]📝 add \"title\" \"description\"[/cyan] - Add a new task")
        self.console.print("[cyan]📋 list[/cyan] - View all tasks")
        self.console.print("[cyan]✏️ update id \"title\" \"description\"[/cyan] - Update a task")
        self.console.print("[cyan]🗑️ delete id[/cyan] - Delete a task")
        self.console.print("[cyan]✅ complete id[/cyan] - Mark task as complete")
        self.console.print("[cyan]⬜ incomplete id[/cyan] - Mark task as incomplete")
        self.console.print("[cyan]🚪 exit[/cyan] - Exit the application")
        self.console.print("")

    def display_tasks(self):
        """
        Display tasks in a colorful Rich Table with emoji status indicators.
        """
        if self.todo_list.is_empty():
            self.console.print("[yellow]📭 No tasks found. Add some tasks![/yellow]")
            return

        table = Table(title="[bold]Your Tasks[/bold]", show_header=True, header_style="bold magenta")
        table.add_column("ID", style="dim", width=5)
        table.add_column("Status", min_width=10)
        table.add_column("Title", min_width=15)
        table.add_column("Description", min_width=20)

        for task in self.todo_list.get_all_tasks():
            status = "✅" if task.completed else "⬜"
            status_text = f"[green]{status} Complete[/green]" if task.completed else f"[red]{status} Incomplete[/red]"
            title = f"[bold]{task.title}[/bold]" if not task.completed else task.title
            table.add_row(
                str(task.id),
                status_text,
                title,
                task.description
            )

        self.console.print(table)

    def parse_command(self, user_input: str) -> tuple:
        """
        Parse user command and extract arguments.

        Args:
            user_input (str): Raw user input

        Returns:
            tuple: (command, args) where command is the command string and args is a list of arguments
        """
        if not user_input.strip():
            return "", []

        parts = user_input.strip().split()
        command = parts[0].lower()
        args = parts[1:] if len(parts) > 1 else []

        # Handle quoted arguments
        if '"' in user_input or "'" in user_input:
            args = []
            current_arg = ""
            in_quotes = False
            quote_char = None

            i = 0
            while i < len(user_input):
                char = user_input[i]

                if char in ['"', "'"] and not in_quotes:
                    in_quotes = True
                    quote_char = char
                    i += 1
                    continue
                elif char == quote_char and in_quotes:
                    in_quotes = False
                    quote_char = None
                    args.append(current_arg)
                    current_arg = ""
                    i += 1
                    # Skip space after closing quote if it's there
                    if i < len(user_input) and user_input[i] == ' ':
                        i += 1
                    continue

                if not in_quotes and char == ' ' and current_arg:
                    args.append(current_arg)
                    current_arg = ""
                elif not (char == ' ' and not current_arg):
                    current_arg += char

                i += 1

            if current_arg:
                args.append(current_arg)

            if args:
                command = args[0].lower()
                args = args[1:]

        return command, args

    def handle_add(self, args: list):
        """
        Handle the 'add' command to add a new task.

        Args:
            args (list): List of arguments for the add command
        """
        if len(args) < 2:
            self.console.print("[red]❌ Error: 'add' command requires title and description.[/red]")
            self.console.print("[yellow]💡 Usage: add \"task title\" \"task description\"[/yellow]")
            return

        title = args[0]
        description = args[1]

        try:
            task = self.todo_list.add_task(title, description)
            self.console.print(f"[green]✅ Task added:[/green] [bold]{task.title}[/bold]")
        except ValueError as e:
            self.console.print(f"[red]❌ Error: {str(e)}[/red]")

    def handle_list(self, args: list):
        """
        Handle the 'list' command to display all tasks.

        Args:
            args (list): List of arguments for the list command (should be empty)
        """
        if args:
            self.console.print("[red]❌ Error: 'list' command takes no arguments.[/red]")
            return

        self.display_tasks()

    def handle_update(self, args: list):
        """
        Handle the 'update' command to update a task.

        Args:
            args (list): List of arguments for the update command
        """
        if len(args) < 3:
            self.console.print("[red]❌ Error: 'update' command requires ID, title and description.[/red]")
            self.console.print("[yellow]💡 Usage: update id \"new title\" \"new description\"[/yellow]")
            return

        try:
            task_id = int(args[0])
        except ValueError:
            self.console.print("[red]❌ Error: Task ID must be a number.[/red]")
            return

        title = args[1]
        description = args[2]

        try:
            updated = self.todo_list.update_task(task_id, title, description)
            if updated:
                self.console.print(f"[green]📝 Task updated:[/green] [bold]{title}[/bold]")
            else:
                self.console.print(f"[red]❌ Error: Task with ID {task_id} not found.[/red]")
        except ValueError as e:
            self.console.print(f"[red]❌ Error: {str(e)}[/red]")

    def handle_delete(self, args: list):
        """
        Handle the 'delete' command to delete a task.

        Args:
            args (list): List of arguments for the delete command
        """
        if len(args) != 1:
            self.console.print("[red]❌ Error: 'delete' command requires exactly one argument (task ID).[/red]")
            self.console.print("[yellow]💡 Usage: delete id[/yellow]")
            return

        try:
            task_id = int(args[0])
        except ValueError:
            self.console.print("[red]❌ Error: Task ID must be a number.[/red]")
            return

        deleted = self.todo_list.delete_task(task_id)
        if deleted:
            self.console.print(f"[green]🗑️ Task deleted![/green]")
        else:
            self.console.print(f"[red]❌ Error: Task with ID {task_id} not found.[/red]")

    def handle_complete(self, args: list):
        """
        Handle the 'complete' command to mark a task as complete.

        Args:
            args (list): List of arguments for the complete command
        """
        if len(args) != 1:
            self.console.print("[red]❌ Error: 'complete' command requires exactly one argument (task ID).[/red]")
            self.console.print("[yellow]💡 Usage: complete id[/yellow]")
            return

        try:
            task_id = int(args[0])
        except ValueError:
            self.console.print("[red]❌ Error: Task ID must be a number.[/red]")
            return

        toggled = self.todo_list.toggle_task_status(task_id)
        if toggled:
            task = self.todo_list.get_task_by_id(task_id)
            if task and task.completed:
                self.console.print(f"[green]✅ Task marked as complete:[/green] [bold]{task.title}[/bold]")
        else:
            self.console.print(f"[red]❌ Error: Task with ID {task_id} not found.[/red]")

    def handle_incomplete(self, args: list):
        """
        Handle the 'incomplete' command to mark a task as incomplete.

        Args:
            args (list): List of arguments for the incomplete command
        """
        if len(args) != 1:
            self.console.print("[red]❌ Error: 'incomplete' command requires exactly one argument (task ID).[/red]")
            self.console.print("[yellow]💡 Usage: incomplete id[/yellow]")
            return

        try:
            task_id = int(args[0])
        except ValueError:
            self.console.print("[red]❌ Error: Task ID must be a number.[/red]")
            return

        toggled = self.todo_list.toggle_task_status(task_id)
        if toggled:
            task = self.todo_list.get_task_by_id(task_id)
            if task and not task.completed:
                self.console.print(f"[green]⬜ Task marked as incomplete:[/green] [bold]{task.title}[/bold]")
        else:
            self.console.print(f"[red]❌ Error: Task with ID {task_id} not found.[/red]")

    def handle_exit(self, args: list):
        """
        Handle the 'exit' command to exit the application.

        Args:
            args (list): List of arguments for the exit command (should be empty)
        """
        if args:
            self.console.print("[red]❌ Error: 'exit' command takes no arguments.[/red]")
            return

        self.console.print("[green]🎉 Thank you for using the Colorful Todo App![/green]")
        self.running = False

    def handle_help(self, args: list):
        """
        Handle the 'help' command to display help information.

        Args:
            args (list): List of arguments for the help command (should be empty)
        """
        if args:
            self.console.print("[red]❌ Error: 'help' command takes no arguments.[/red]")
            return

        self.display_menu()

    def handle_command(self, user_input: str):
        """
        Handle a user command by parsing and executing it.

        Args:
            user_input (str): Raw user input
        """
        command, args = self.parse_command(user_input)

        if command == 'add':
            self.handle_add(args)
        elif command == 'list':
            self.handle_list(args)
        elif command == 'update':
            self.handle_update(args)
        elif command == 'delete':
            self.handle_delete(args)
        elif command == 'complete':
            self.handle_complete(args)
        elif command == 'incomplete':
            self.handle_incomplete(args)
        elif command == 'exit':
            self.handle_exit(args)
        elif command == 'help':
            self.handle_help(args)
        else:
            self.console.print(f"[red]❌ Unknown command: {command}[/red]")
            self.console.print("[yellow]💡 Type 'help' for available commands.[/yellow]")

    def run(self):
        """
        Run the main application loop.
        """
        self.display_welcome()

        while self.running:
            try:
                user_input = Prompt.ask("[bold blue]Enter command[/bold blue]")
                self.handle_command(user_input)
            except KeyboardInterrupt:
                self.console.print("\n[red]👋 Exiting due to keyboard interrupt...[/red]")
                self.running = False
            except EOFError:
                self.console.print("\n[red]👋 Exiting due to end of input...[/red]")
                self.running = False


def main():
    """
    Main entry point for the application.
    """
    app = TodoApp()
    app.run()


if __name__ == "__main__":
    main()