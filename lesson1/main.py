from connection import (
    create_table,
    create_task,
    show_task,
    get_task_by_id,
    update_task,
    delete_task,
)

while True:
    create_table()
    n = int(input("===Menu===\n1)Create task\n2)Viev Task\n3)Find task by id\n4)Update task\n5)Delete task\n0)Exit\nChouse one: "))
    match n:
        case 1:
            print("Create task!")
            title = input("Enter title your task: ")
            caption = input("Enter caption your task: ")
            status = create_task(title, caption)
            if status == True:
                print("Create task sucssecfull")
            else:
                print("Error in create")

        case 2:
            print("Your tasks!")
            tasks = show_task()
            if tasks:
                for task in tasks:
                    print(f"""
Task id: {task[0]}
Task title: {task[1]}
Task caption: {task[2]}    
Task created at: {task[3]}
Task status: {task[4]}       
                          """)
            else:
                print("Tasks not found")

        case 3:
            print("Find task by id!")
            task_id = int(input("Enter task id: "))
            task = get_task_by_id(task_id)
            if task:
                print(f"""
Task id: {task[0]}
Task title: {task[1]}
Task caption: {task[2]}    
Task created at: {task[3]}
Task status: {task[4]}       
                      """)
            else:
                print("Task not found")

        case 4:
            print("Update task!")
            task_id = int(input("Enter task id: "))
            task = get_task_by_id(task_id)
            if task:
                title = input("Enter new title: ")
                caption = input("Enter new caption: ")
                status_input = input("Is task done? (yes/no): ")
                new_status = True if status_input == "yes" else False
                status = update_task(task_id, title, caption, new_status)
                if status == True:
                    print("Update task sucssecfull")
                else:
                    print("Error in update")
            else:
                print("Task not found")

        case 5:
            print("Delete task!")
            task_id = int(input("Enter task id: "))
            status = delete_task(task_id)
            if status == True:
                print("Delete task sucssecfull")
            else:
                print("Task not found or error in delete")

        case 0:
            print("Exit")
            break
        case _:
            print("Error in chouse operation")



is_login = None
if is_login = None
регистр, вфход