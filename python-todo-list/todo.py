tasks = []

while True:
    print("\n" + "="*35)
    print("✨        TO-DO LIST        ✨")
    print("="*35)

    print("1️⃣  View Tasks")
    print("2️⃣  Add Task")
    print("3️⃣  Delete Task")
    print("4️⃣  Exit")

    choice = input("\n💭 Enter your choice: ")

    # VIEW TASKS
    if choice == "1":
        print("\n📋 YOUR TASKS:")

        if len(tasks) == 0:
            print("😴 No tasks available.")
        else:
            for i, task in enumerate(tasks, start=1):
                print(f"✅ {i}. {task}")

    # ADD TASK
    elif choice == "2":
        task = input("\n📝 Enter new task: ")
        tasks.append(task)
        print("✨ Task added successfully!")

    # DELETE TASK
    elif choice == "3":
        if len(tasks) == 0:
            print("\n🚫 No tasks to delete.")
        else:
            print("\n📌 Current Tasks:")

            for i, task in enumerate(tasks, start=1):
                print(f"{i}. {task}")

            task_num = int(input("\n❌ Enter task number to delete: "))

            if 1 <= task_num <= len(tasks):
                removed = tasks.pop(task_num - 1)
                print(f"🗑️ Deleted: {removed}")
            else:
                print("⚠️ Invalid task number.")

    # EXIT
    elif choice == "4":
        print("\n🌸 Goodbye! Stay productive 🌸")
        break

    else:
        print("\n⚠️ Invalid choice. Try again.")