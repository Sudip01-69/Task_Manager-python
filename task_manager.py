import json

try:
    f = open("tasks.json", "r")
    task = json.load(f)
    f.close()
except:
    task = []

def save_task():
    f = open("tasks.json", "w")
    json.dump(task, f)
    f.close()


def add_task():
    user_input=input("Enter task you want to add ")
    priority_input=input("Enter its priority? High/Medium/Low")
    dueDate_input=input("Enter due date of task")
    dict={"title":user_input, "status":"Not started","priority":priority_input,"Due Date":dueDate_input}
    task.append(dict)
    save_task()
    

def view_task():
    for work in task:
        print(work["title"], ":", work["status"],":",work["priority"],":",work["Due Date"])

def mark_task():
    user_input3=input("Enter the title you want to change")
    found=False
    for work in task:
        if(work["title"]==user_input3):
            work["status"]=("Done")
            found=True
            save_task()
            break
    if(found==False):
        print("Title didn't match")


def delete_task():
    user_input4=input("Enter the title of task you want to delete")
    found=False
    for work in task:
        
        if(work["title"]==user_input4):
            task.remove(work)
            found=True
            save_task()
            break
    if(found==False):
        print("Title didn't match")



while True:
    print("1. Add Task")
    print("2. View Task")
    print("3. Change status")
    print("4. Delete task")
    print("5. Exit")

    user_input2=int(input("Enter the number for operation you want to perform "))

    if(user_input2==1):
        add_task()

    elif(user_input2==2):
        view_task()

    elif(user_input2==3):
        mark_task()

    elif(user_input2==4):
        delete_task()

    elif(user_input2==5):
        break
