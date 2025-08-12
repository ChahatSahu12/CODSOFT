#Show the Task...
def show_tasks(tasks):
    if not tasks:
        print("No tasks in the List")
    else:
        for index, task in enumerate(tasks):
            print(f"{index + 1}. {task}")

#Add New Task.....
def add_task(tasks):
    task = input("Enter the task: ")
    tasks.append(task)
    print(f"{task} added sucessfully")

#Delete Complete Tasks.......
def delete_task(tasks):
    show_tasks(tasks)
    num = int(input("Enter task number to delete: "))-1 
    if 0 <= num < len(tasks):
        tasks.pop(num)
    else:
        print("Invalid task number")

#Code Function...
def main():
    tasks = []
    while True:
        print("\n1. Show Tasks\n2. Add Task\n3. Delete Task\n4. Exit")
        choice = input("Choose option: ")

        if choice == "1":
            show_tasks(tasks)
        elif choice == "2":
            add_task(tasks)
        elif choice == "3":
            delete_task(tasks)
        elif choice == "4":
            break
        else:
            print("Invalid choice")

#Run the Code......
main()