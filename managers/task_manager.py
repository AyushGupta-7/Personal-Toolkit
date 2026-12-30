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
        pass


    def update_task(self):
        pass


    def delete_task(self):
        pass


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