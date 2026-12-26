import json
from pathlib import Path

TASKS_FILE = Path("tasks.json")llllllllllllllllllll


def load_tasks() -> list[dict]:
    if TASKS_FILE.exists():
        return json.loads(TASKS_FILE.read_text(encoding="utf-8"))
    return []


def save_tasks(tasks: list[dict]) -> None:
    TASKS_FILE.write_text(json.dumps(tasks, indent=2), encoding="utf-8")


def show_tasks(tasks: list[dict]) -> None:
    if not tasks:
        print("\nNo tasks yet.")
        return
    print("\nYour Tasks:")
    for idx, task in enumerate(tasks, start=1):
        status = "x" if task["done"] else " "
        print(f"  {idx}. [{status}] {task['title']}")


def main() -> None:
    tasks = load_tasks()

    while True:
        print("\n--- Menu ---")
        print("1. View tasks")
        print("2. Add task")
        print("3. Mark task done")
        print("4. Delete task")
        print("5. Exit")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            show_tasks(tasks)
        elif choice == "2":
            title = input("Task title: ").strip()
            if title:
                tasks.append({"title": title, "done": False})
                save_tasks(tasks)
                print("Task added.")
        elif choice == "3":
            show_tasks(tasks)
            num = input("Task number to mark done: ").strip()
            if num.isdigit() and 1 <= int(num) <= len(tasks):
                tasks[int(num) - 1]["done"] = True
                save_tasks(tasks)
                print("Marked as done.")
        elif choice == "4":
            show_tasks(tasks)
            num = input("Task number to delete: ").strip()
            if num.isdigit() and 1 <= int(num) <= len(tasks):
                removed = tasks.pop(int(num) - 1)
                save_tasks(tasks)
                print(f"Deleted: {removed['title']}")
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid option, try again.")


if __name__ == "__main__":
    main()
