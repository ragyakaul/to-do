import requests
import json

"""
-Add tasks to list
-Populate task details
-Update tasks (change details)
-Delete tasks 
"""

"""
# This will be the REST API todo list

api_url = "https://jsonplaceholder.typicode.com/todos"

todo = {"userId": 1, "title": "Buy milk", "completed": False}

headers = {"Content-Type": "application/json"} 
response = requests.post(api_url, data=json.dumps(todo), headers=headers)

# response = requests.get(api_url)

response.json()

print(response.json())

print(response.status_code)


# print(response.headers["Content-Type"])

"""


# Simple CLI ToDo List

taskList = [
    {
        "title": "Grocery Shopping",
        "completed": False
    }
]

def addTask(task: dict):
    taskList.append(task)

def deleteTask(task: dict):
    taskList.remove(task)

def listTasks():
    for task in taskList:
        print(task)

def completeTask(task: dict):
    print(taskList[task["completed"]])
    taskList[task["completed"]] = True
    print(taskList[task["completed"]])
    print(taskList)
    #task["completed"] = True


addTask({"title": "Coding Task", "completed": False})
addTask({"title": "Dancing", "completed": False})


listTasks()
completeTask({"title": "Dancing", "completed": False})
print("Post completion:")
listTasks()

