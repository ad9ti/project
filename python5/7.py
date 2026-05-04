#Create a Todo list Manager where users can add, view, and remove tasks. Use List for storing tasks.
tasks = []

def add():
    task = input("new task: ")
    tasks.append(task)

def view():
    if len(tasks) == 0:
        print("No tasks")
    else:
        print("Your Tasks:")
        for i in range(len(tasks)):
            print(i + 1, ".", tasks[i])
        print()

def remove():
    view()
    if len(tasks) == 0:
        return
    
    task_number = int(input("Enter task number to remove: "))
    if 1 <= task_number <= len(tasks):
        removed = tasks.pop(task_number - 1)
        print("Removed task:", removed)
    else:
        print("Invalid number")
    

while True:
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Remove Task")
    print("4. Exit")

    choice = int(input())

    if choice == 1:
        add()
    elif choice == 2:
        view()
    elif choice == 3:
        remove()
    elif choice == 4:
        break
    else:
        print("Invalid number")