import json
import os
from datetime import date

FILE = "tasks.json"

def load():
    if not os.path.exists(FILE):
        return []
    with open(FILE) as f:
        return json.load(f)

def save(tasks):
    with open(FILE, "w") as f:
        json.dump(tasks, f, indent=2)

def next_id(tasks):
    return max((t["id"] for t in tasks), default=0) + 1

def show_tasks(tasks):
    if not tasks:
        print("  (no tasks)")
        return
    print(f"\n  {'ID':<5} {'PRIORITY':<10} {'DATE':<12} TITLE")
    print("  " + "-" * 50)
    for t in tasks:
        status = "✓" if t["done"] else "○"
        print(f"  {status} {t['id']:<4} {t['priority']:<10} {t['date']:<12} {t['title']}")

def add_task():
    tasks = load()
    title = input("  Task title: ").strip()
    if not title:
        print("  Title can't be empty!")
        return
    print("  Priority: 1) High  2) Medium  3) Low")
    p = input("  Choose (1-3): ").strip()
    priority = {"1": "High", "2": "Medium", "3": "Low"}.get(p, "Medium")
    task = {
        "id": next_id(tasks),
        "title": title,
        "priority": priority,
        "done": False,
        "date": str(date.today()),
    }
    tasks.append(task)
    save(tasks)
    print(f"   Added: \"{title}\" [{priority}]")

def view_tasks():
    tasks = load()
    print("\n  --- All Tasks ---")
    show_tasks([t for t in tasks if not t["done"]])
    done = [t for t in tasks if t["done"]]
    if done:
        print("\n  --- Completed ---")
        show_tasks(done)

def complete_task():
    tasks = load()
    show_tasks([t for t in tasks if not t["done"]])
    try:
        tid = int(input("\n  Enter task ID to mark done: "))
    except ValueError:
        print("  Invalid ID!")
        return
    for t in tasks:
        if t["id"] == tid:
            t["done"] = True
            save(tasks)
            print(f"   \"{t['title']}\" marked as done!")
            return
    print("  Task not found!")

def delete_task():
    tasks = load()
    show_tasks(tasks)
    try:
        tid = int(input("\n  Enter task ID to delete: "))
    except ValueError:
        print("  Invalid ID!")
        return
    new = [t for t in tasks if t["id"] != tid]
    if len(new) == len(tasks):
        print("  Task not found!")
    else:
        save(new)
        print("  🗑️  Task deleted!")

def search_tasks():
    keyword = input("  Search: ").strip().lower()
    tasks = load()
    results = [t for t in tasks if keyword in t["title"].lower()]
    if results:
        show_tasks(results)
    else:
        print("  No tasks found.")

# ── main menu

def main():
    print("\n  Welcome to To-Do Manager!")
    while True:
        print("\n  1. Add task")
        print("  2. View tasks")
        print("  3. Mark task as done")
        print("  4. Delete task")
        print("  5. Search tasks")
        print("  6. Quit")

        choice = input("\n  Choose (1-6): ").strip()

        if   choice == "1": add_task()
        elif choice == "2": view_tasks()
        elif choice == "3": complete_task()
        elif choice == "4": delete_task()
        elif choice == "5": search_tasks()
        elif choice == "6": print("\n  Goodbye! \n"); break
        else: print("  Invalid choice, try again.")

if __name__ == "__main__":
    main()