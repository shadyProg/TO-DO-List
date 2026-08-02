import json
import time
from typing import Final


VAR_name = "model/DataBase.json"

class Task:
    id = 0
    def __init__(self,Title=None, description=None, status=None):
        Task.id += 1
        self.id = Task.id
        self.title = Title
        self.description = description
        self.status = status
        self.Time_of_created: Final = time.strftime("%Y-%m-%d %H:%M:%S", time.localtime())
        self.Last_update = time.strftime("%Y-%m-%d %H:%M:%S", time.localtime())
    
    @classmethod
    def from_json(cls, filename=VAR_name):
        with open(filename, "r") as file:
            data = json.load(file)

        task = cls(
            data["Title"],
            data["description"],
            data["status"]
        )
        task.id = data["id"]

        task.Time_of_created = data["Time_of_created"]
        task.Last_update = data["Last_update"]

        return task
    
    @staticmethod
    def from_json_to_dict(data):
        with open(VAR_name, "r") as file:
            data = json.load(file)
        return  data 
    """
    return a dictionary representation of the task object 
    {
        "id": data["id"],
        "description": data["description"],
        "status": data["status"],
        "Time_of_created": data["Time_of_created"],
        "Last_update": data["Last_update"]
        }
        that extract the data from the json file and return it as a dictionary
        """
    
    @classmethod
    def from_dict(cls, data):

        task = cls(
            data["Title"],
            data["description"],
            data["status"]
        )
        task.id = data["id"]        
        task.Time_of_created = data["Time_of_created"]
        task.Last_update = data["Last_update"]

        return task
    
    def to_dict(self):
            return {
                "id": self.id,
                "Title": self.title,
                "description": self.description,
                "status": self.status,
                "Time_of_created": self.Time_of_created,
                "Last_update": self.Last_update
            }
    

class TaskManager:# handel task in the file
    def __init__(self, filename=VAR_name):
        self.filename = filename
        self.tasks = self.load_tasks()
        

    def load_tasks(self):
        try:
                            
            data = Task.from_json_to_dict(self.filename)
            return [Task.from_dict(task) for task in data]
            """
            for data in data:
                task = Task(
                    data["id"],
                    data["description"],
                    data["status"]
                )
                task.Time_of_created = data["Time_of_created"]
                task.Last_update = data["Last_update"]
                self.tasks.append(task)
            Load tasks from the JSON file and return a list of Task objects.    
            """
        except FileNotFoundError:
            return []
        except json.JSONDecodeError:
                    return []
        except Exception :
                            return []

    def save_tasks(self):
        try:
            
            with open(self.filename, 'w') as file:
                json.dump([task.to_dict() for task in self.tasks], file, indent=4)
        except FileNotFoundError:
            print (FileNotFoundError)
        except :
                    print ("Error in save file")
    def add_task(self, task):
        self.tasks.append(task)
        self.save_tasks()
        return True
    

    def view_tasks(self):
        return self.tasks

    def edit_task(self, index, newStatus=None):
        if 0 <= index <= len(self.tasks):
            self.tasks[index-1].status = newStatus
            
            self.Last_update = time.strftime("%Y-%m-%d %H:%M:%S", time.localtime())
            self.save_tasks()
            return True
        return False

    def delete_task(self, index):
        if 0 <= index <= len(self.tasks):
            index=index-1
            del self.tasks[index]
            self.save_tasks()
            return True
        return False






"""
manager = TaskManager("tasks.json")
manager.add_task(Task( "Buy groceries", "Pending"))
manager.add_task(Task( "readABook", "done"))
print(manager.tasks[0].to_dict())
"""