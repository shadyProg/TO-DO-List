def display_Menu():
    print('='*25 +'Menu_Of_Commend'+ '='*25 )
    print("1. --add-task or -a")
    print("2. --view-tasks or -v ")
    print("3. --edit-Tasks or -E")
    print("4. --delete-Task")
    print("4. --help or -h")
    print('='*25 +'================'+ '='*25 )

def help():
    return f"""
            Syntax:
            python3 main.py <option> <task>
            
            Menu_Of_Commend:
            
            --add-task or -a      > add new task 
            --view-tasks or -V    > view all tasks
            --view-Symmary or -v  > view id and title of tasks
            --edit-Tasks or -E    > Edit on status
            --delete-Task         > Delete  task  'By index #  not ID'
            --help or -h          > view help  is  commend and syntax
            """


def display_edit(task):

    print('='*25 +'Menu_Edit'+ '='*25 )
    print("Before edit Enter id of task you want to edit")
    display_Summary_tasks(task)
    print("1. Edit Title")
    print("2. Edit Description")
    print("3. Edit Status")
    print("4. Delete Task")
    print("5. Exit")
    print('='*25 +'===='+ '='*25 )

def get_user_choice():
    while True:
        try:
            choice = int(input("Enter your choice (1-5): "))
            if 1 <= choice <= 5:
                return choice
            else:
                print("Invalid choice. Please enter a number between 1 and 5.")
        except ValueError:
            print("Invalid input. Please enter a number between 1 and 5.")

def display_tasks(tasks):
    if not tasks:
        print("No tasks available.")
        return

    print("\nCurrent Tasks:")
    for index, task in enumerate(tasks):
        print(f"""
            {index + 1}#
            ID: {task.id}
            Description: {task.description}
            Status: {task.status}
            Created At: {task.Time_of_created}
            Last Updated: {task.Last_update}""")

def display_Summary_tasks(tasks):
    if not tasks:
        print("No tasks available.")
        return

    print("\nCurrent Tasks:")
    for index, task in enumerate(tasks):
        print(f"""
            {index + 1}#
            ID: {task.id}
            Title: {task.title}
            """)

