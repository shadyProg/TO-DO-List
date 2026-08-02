
from model.index import TaskManager , Task 
from template import index as template
import sys
#sys.argv[]
if __name__ == "__main__":

    status=['todo', 'in-progress', 'done']
    manager = TaskManager("model/DataBase.json")
    print(manager.tasks[0].to_dict())

    
    if len(sys.argv) == 1 :
        
        template.display_Menu()
        print("*******************")
        template.display_tasks(manager.view_tasks())
    elif (sys.argv[1] == '--view-tasks' ) or (sys.argv[1] == '-V' ) :
        template.display_tasks(manager.view_tasks())
    elif (sys.argv[1] == '--view-symmary' ) or (sys.argv[1] == '-v' ) :
            template.display_Summary_tasks(manager.view_tasks())
    elif (sys.argv[1] == '--help' ) or (sys.argv[1] == '-h' ) :
            print(template.help())
    

    elif (sys.argv[1] == '--delete-task' ) and len(sys.argv) == 3 :
            try:
                num = int(sys.argv[2])
                if manager.delete_task(num):
                      print('the Task has Deleted *_* ')
                else:
                    print('Some Thing is wrong')
            
            except ValueError:
                print('Enter id as numeric')
            

    elif (sys.argv[1] == '--add-task' ) or (sys.argv[1] == '-a' ) :
            Title= input('Enter the titel :')
            description= input('Enter the description :')
            print("Choise number of (1.todo, 2.in-progress, 3.done)")
            choiseState= status[int(input('Enter the status :'))-1]
            if manager.add_task(Task(Title,description,choiseState)):
                print('Add task Successfull')
            else:
                print('the task not has created')

    elif (sys.argv[1] == ' --edit-Tasks' ) or (sys.argv[1] == '-E' ) :
                if  len(sys.argv) == 3 :
                    print("Choise number of (1.todo, 2.in-progress, 3.done)")

                    newStatus= status[int(input('Enter the newStatus :'))-1]
                    if manager.edit_task(int(sys.argv[2]),newStatus):
                        print('Edit task Successfull') 
                    else:
                        print('Some Thing is wrong')
                else:
                    template.display_Summary_tasks(manager.view_tasks())
                    print("Enter id of task as argumment")
                
    else:
        print('Not found your option')
        