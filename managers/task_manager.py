import json
import os
from models.task import Tasks

class Taskmanager:

    def __init__(self, file_path = "data/task.json"):
        self.file_path = file_path
        self.tasks = []
        self.load_tasks()


    def load_tasks(self):
        pass


    def save_tasks(self):
        pass


    def view_tasks(self):
        pass


    def complete_task(self):
        pass


    def update_task(self):
        pass


    def delete_task(self):
        pass


    def create_tasks(self):
        pass