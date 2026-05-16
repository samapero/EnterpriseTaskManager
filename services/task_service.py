from models.task import Task
from utils.file_handler import read_json, write_json
from typing import List, Optional

TASKS_FILE = "tasks.json"

class TaskService:
    @staticmethod
    def get_all_tasks() -> List[Task]:
        data = read_json(TASKS_FILE)
        return [Task.from_dict(t) for t in data]

    @staticmethod
    def get_tasks_by_user(user_id: str) -> List[Task]:
        tasks = TaskService.get_all_tasks()
        return [t for t in tasks if t.user_id == user_id]

    @staticmethod
    def create_task(task: Task) -> bool:
        tasks = TaskService.get_all_tasks()
        tasks.append(task)
        return write_json(TASKS_FILE, [t.to_dict() for t in tasks])

    @staticmethod
    def update_task(updated_task: Task) -> bool:
        tasks = TaskService.get_all_tasks()
        for i, t in enumerate(tasks):
            if t.task_id == updated_task.task_id:
                tasks[i] = updated_task
                return write_json(TASKS_FILE, [t.to_dict() for t in tasks])
        return False

    @staticmethod
    def delete_task(task_id: str) -> bool:
        tasks = TaskService.get_all_tasks()
        initial_length = len(tasks)
        tasks = [t for t in tasks if t.task_id != task_id]
        if len(tasks) < initial_length:
            return write_json(TASKS_FILE, [t.to_dict() for t in tasks])
        return False

    @staticmethod
    def get_task_by_id(task_id: str) -> Optional[Task]:
        tasks = TaskService.get_all_tasks()
        for t in tasks:
            if t.task_id == task_id:
                return t
        return None
