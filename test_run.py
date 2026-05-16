from services.auth_service import AuthService
from services.task_service import TaskService
from models.task import Task

def test_system():
    print("--- Testing Auth Service ---")
    # Register or login
    user = AuthService.register_user("testuser", "password123")
    if user:
        print(f"Registered User: {user.username} (ID: {user.user_id})")
    else:
        print("User already exists. Logging in...")
        user = AuthService.login_user("testuser", "password123")
        if user:
            print(f"Logged In User: {user.username} (ID: {user.user_id})")
        else:
            print("Login failed.")
            return

    print("\n--- Testing Task Service ---")
    # Create Task
    new_task = Task(user_id=user.user_id, title="Complete Module 1", description="Finish Baseline phase")
    TaskService.create_task(new_task)
    print(f"Created Task: '{new_task.title}' with ID: {new_task.task_id}")

    # Get Tasks
    tasks = TaskService.get_tasks_by_user(user.user_id)
    print(f"\nUser Tasks ({len(tasks)} found):")
    for t in tasks:
        print(f" - {t.title} [Status: {t.status}]")

    # Update Task
    if tasks:
        task_to_update = tasks[0]
        task_to_update.status = "Completed"
        TaskService.update_task(task_to_update)
        print(f"\nUpdated Task Status to: {task_to_update.status}")

if __name__ == "__main__":
    test_system()
