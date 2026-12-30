import json
import os
from models.task import Task

class TaskManager:

    def __init__(self, file_path = "data/tasks.json"):
        self.file_path = file_path
        self.tasks = []
        self.load_tasks()


    def load_tasks(self):
        if os.path.exists(self.file_path):
            with open(self.file_path, "r") as f:
                try:
                    data = json.load(f)
                    self.tasks = [Task(**item) for item in data]

                except json.JSONDecodeError:
                    self.tasks = []


    def save_tasks(self):
        os.makedirs(os.path.dirname(self.file_path), exist_ok=True)
        data = [tasks.__dict__ for tasks in self.tasks]
        
        with open(self.file_path, "w") as f:
            json.dump(data, f, indent=4)


    def view_tasks(self):
        if not self.tasks:
            print("\nNo Task Found")
            return

        print(f"\n----- All Tasks ({len(self.tasks)}) -----")
        for index, task in enumerate(self.tasks, start=1):
            print(f"\n[{index}] ID: {task.id}")
            print(f"    Name: {task.name}")
            print(f"    Status: {task.status}")
            print(f"    Priority: {task.priority}")


    def complete_task(self):
        task_id = int(input("Enter task id: "))
        
        for task in self.tasks:
            if task.id == task_id:
                new_status = "Completed"

                if new_status:
                    task.status = new_status

                self.save_tasks()
                print("Status updated to complete")
                return


    def update_task(self):
        task_id = int(input("Enter task id: "))

        for task in self.tasks:
            if task.id == task_id:
                print("\nLeave blank and press Enter to keep the current value.")

                new_id = input(f"Enter task ID [{task.id}]: ")
                new_name = input(f"Enter task name [{task.name}]: ")
                new_status = input(f"Enter status [{task.status}]: ")
                new_priority = input(f"Enter priority (High/min/low) [{task.priority}]: ")


                if new_id:
                    task.id = new_id
                if new_name:
                    task.name = new_name
                if new_status:
                    task.status = new_status
                if new_priority:
                    task.priority = new_priority

                self.save_tasks()
                print("\nTask updated successfully!")
                return

        print("Task not found")


    def delete_task(self):
        task_id = int(input("Enter task id: "))

        for task in self.tasks:
            if task.id == task_id:
                self.tasks.remove(task)
                self.save_tasks()
                print("Task deleted successfully!")
                return

        print("Task not found")



    def create_tasks(self):
        id = int(input("Enter task ID: "))
        name = str(input("Enter task name: "))
        status = str(input("Enter status: "))
        priority = str(input("Enter priority (High/min/low): "))


        task = Task(
            id = id,
            name = name,
            status = status,
            priority = priority,
        )

        self.tasks.append(task)
        self.save_tasks()
        return task