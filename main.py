
from model.index import TaskManager , Task 
from template import index as template
import sys
#sys.argv[]
if __name__ == "__main__":
   
    
    manager = TaskManager("tasks.json")
    #manager.add_task(Task( "general","Buy groceries", "Pending"))
    #manager.add_task(Task( "general","readABook", "done"))
    #print(manager.tasks[0].to_dict())
   
    
    if len(sys.argv) == 1 :
        
        template.display_Menu()
        print("*******************")
        template.display_tasks(manager.view_tasks())
    elif (sys.argv[1] == '--view-tasks' ) or (sys.argv[1] == '-v' ) :
        template.display_tasks(manager.view_tasks())

    elif (sys.argv[1] == '--help' ) or (sys.argv[1] == '-h' ) :
            print(template.help())
    

    elif (sys.argv[1] == '--delete-Task' ) and len(sys.argv) == 3 :
            try:
                num = int(sys.argv[2])
                if manager.delete_task(sys.argv[2]):
                      print('the Task has Deleted *_* ')
                else:
                      print('Some Thing is wrong')
              
            except ValueError:
                 print('Enter id as numeric')
            

    elif (sys.argv[1] == '--add-task' ) or (sys.argv[1] == '-a' ) :
            Title= input('Enter the titel :')
            description= input('Enter the description :')
            status= input('Enter the status :')
            manager.add_task(Task(Title,description,status))
            print('Add task Successfull')

    elif (sys.argv[1] == ' --edit-Tasks or -E' ) or (sys.argv[1] == '-E' ) :
                newStatus= input('Enter the newStatus :')
                if manager.edit_task(sys.argv[2],newStatus=None):
                    print('Edit task Successfull') 
                else:
                    print('Some Thing is wrong')
                       
    else:
         print('Not found your option')