# PHASE 3: COMPLETE - With file saving!
import json
import os

TASKS_FILE = "mytasks.json"

def load_tasks():
    """Load tasks from JSON file"""
    if os.path.exists(TASKS_FILE):
        try:
            with open(TASKS_FILE, 'r') as f:
                data = json.load(f)
                print(f"📂 Loaded {len(data)} tasks from {TASKS_FILE}")
                return data
        except:
            print("⚠️ Corrupted file, starting fresh")
    return []

def save_tasks(tasks):
    """Save tasks to JSON file"""
    try:
        with open(TASKS_FILE, 'w') as f:
            json.dump(tasks, f, indent=2)
        print(f"💾 Saved {len(tasks)} tasks to {TASKS_FILE}")
    except Exception as e:
        print(f"❌ Save error: {e}")

# Load tasks on startup
tasks = load_tasks()

def show_menu():
    completed = sum(1 for t in tasks if t["completed"])
    total = len(tasks)
    print("\n" + "═" * 60)
    print(f"📋 TODO LIST MANAGER     ({completed}/{total} completed)")
    print("═" * 60)
    print("1. ➕ Add Task")
    print("2. 📋 View All")
    print("3. ✅ Mark Complete")
    print("4. 🗑️ Delete Task")
    print("5. 💾 Save & Exit")
    print("═" * 60)

def display_tasks():
    if not tasks:
        print("📭 No tasks! Add some first.")
        return False
    
    print("\n📋 YOUR TASKS:")
    print("ID | Status | Description")
    print("-" * 40)
    for task in tasks:
        status = "✅" if task["completed"] else "⏳"
        print(f"{task['id']:2d} | {status:5} | {task['description']}")
    return True

# MAIN PROGRAM LOOP
print("🚀 Starting TODO List Manager...")
while True:
    show_menu()
    choice = input("➤ ").strip()
    
    if choice == '1':
        desc = input("📝 New task: ").strip()
        if desc:
            tasks.append({
                "id": len(tasks) + 1,
                "description": desc,
                "completed": False
            })
            print("✅ Added!")
    
    elif choice == '2':
        display_tasks()
    
    elif choice == '3':
        if display_tasks():
            try:
                tid = int(input("Task ID: "))
                for task in tasks:
                    if task["id"] == tid:
                        task["completed"] = True
                        print(f"✅ '{task['description']}' completed!")
                        break
                else:
                    print("❌ ID not found!")
            except ValueError:
                print("❌ Invalid ID!")
    
    elif choice == '4':
        if display_tasks():
            try:
                tid = int(input("Delete ID: "))
                global Tasks
                tasks = [t for t in tasks if t["id"] != tid]
                print("🗑️ Deleted!")
            except ValueError:
                print("❌ Invalid ID!")
    
    elif choice == '5':
        save_tasks(tasks)
        print("\n✨ All changes saved! Goodbye!")
        break
    
    else:
        print("❌ Choose 1-5!")

print("🎉 Project complete!")