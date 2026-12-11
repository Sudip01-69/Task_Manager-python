# task=[]
# choice="yes"
# while(choice=="yes"):
#     user_input=input("Enter task you want to add ")
#     new_dict={"title":user_input , "status":"Not started" }
#     task.append(new_dict)
#     choice=input("Do you want to add more? yes/no ")

# for work in task:
#     print(work["title"],work["status"])

task=[]
while True:
    print("1. Add task")
    print("2. View Task")
    print("3. Update Status")
    print("4. Delete")
    print("5. Exit")
    choice=int(input("Enter the no.of operation"))
    if(choice==1):
        user_input=input("Enter task you want to add ")
        new_dict={"title":user_input , "status":"Not started" }
        task.append(new_dict) 

    elif(choice==2):
        for work in task:
            print(work["title"],work["status"])

    elif(choice==3):
        user_input2=input("Enter the task you want to mark")
        for work in task:
            if(work["title"]==user_input2):
                work["status"]=("Done")

    elif(choice==4):
        user_input3=input("Enter the task you want to delete")
        for work in task:
            if(work["title"]==user_input3):
                task.remove(work)

    elif(choice==5):
        break    
