import json
import os

# -------------------- Task Class --------------------
class Task:
    def __init__(self, task_id, title, completed=False):
        self.id = task_id
        self.title = title
        self.completed = completed

    def to_dict(self):
        """Serialize Task object to dictionary"""
        return {
            "id": self.id,
            "title": self.title,
            "completed": self.completed
        }

    @staticmethod
    def from_dict(data):
        """Deserialize dictionary to Task object"""
        return Task(
            task_id=data["id"],
            title=data["title"],
            completed=data["completed"]
        )


# -------------------- Todo Manager --------------------
class TodoManager:
    def __init__(self, filename="todos.json"):
        self.filename = filename
        self.tasks = []
        self.load_tasks()

    def load_tasks(self):
        """Load tasks from JSON file"""
        if os.path.exists(self.filename):
            with open(self.filename, "r") as file:
                data = json.load(file)
                self.tasks = [Task.from_dict(item) for item in data]

    def save_tasks(self):
        """Save tasks to JSON file"""
        with open(self.filename, "w") as file:
            json.dump([task.to_dict() for task in self.tasks], file, indent=4)

    def add_task(self, title):
        task_id = 1 if not self.tasks else self.tasks[-1].id + 1
        new_task = Task(task_id, title)
        self.tasks.append(new_task)
        self.save_tasks()

    def list_tasks(self):
        return self.tasks

    def update_task(self, task_id, new_title=None, completed=None):
        for task in self.tasks:
            if task.id == task_id:
                if new_title is not None:
                    task.title = new_title
                if completed is not None:
                    task.completed = completed
                self.save_tasks()
                return True
        return False

    def delete_task(self, task_id):
        for task in self.tasks:
            if task.id == task_id:
                self.tasks.remove(task)
                self.save_tasks()
                return True
        return False


# -------------------- CLI Application --------------------
class TodoApp:
    def __init__(self):
        self.manager = TodoManager()

    def menu(self):
        print("\n==== TODO APP ====")
        print("1. Add Todo")
        print("2. View Todos")
        print("3. Update Todo")
        print("4. Delete Todo")
        print("5. Exit")

    def run(self):
        while True:
            self.menu()
            choice = input("Choose an option: ")

            if choice == "1":
                title = input("Enter task title: ")
                self.manager.add_task(title)
                print("Task added successfully.")

            elif choice == "2":
                tasks = self.manager.list_tasks()
                if not tasks:
                    print("No tasks found.")
                else:
                    for task in tasks:
                        status = "✓" if task.completed else "✗"
                        print(f"[{task.id}] {task.title} - {status}")

            elif choice == "3":
                task_id = int(input("Enter task ID: "))
                new_title = input("New title (leave blank to keep): ")
                completed_input = input("Mark completed? (y/n/leave blank): ")

                completed = None
                if completed_input.lower() == "y":
                    completed = True
                elif completed_input.lower() == "n":
                    completed = False

                updated = self.manager.update_task(
                    task_id,
                    new_title if new_title else None,
                    completed
                )

                print("Task updated." if updated else "Task not found.")

            elif choice == "4":
                task_id = int(input("Enter task ID to delete: "))
                deleted = self.manager.delete_task(task_id)
                print("Task deleted." if deleted else "Task not found.")

            elif choice == "5":
                print("Goodbye!")
                break

            else:
                print("Invalid choice. Try again.")


# -------------------- Entry Point --------------------
if __name__ == "__main__":
    app = TodoApp()
    app.run()
