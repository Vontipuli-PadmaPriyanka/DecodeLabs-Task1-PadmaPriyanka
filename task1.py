#creating list
my_task = []
#actions performed in to do list
while True:
    print('/n--------TO-DO List--------')
    print('1,Add new plan')
    print('2.View Plans')
    print('3.Remove Plan')
    print('4.Exit')
    
    choice = input('Enter your choice: ')
    
    if choice =='1':
        #new plan is created as below and inserted into list
        newplan = input('Enter new plan to add: ')
        my_task.append(newplan)
        print('Your New Plan is added sucessfully')   
    elif choice =='2':
        #displaying plans in the list
        if len(my_task) == 0:
            print('No Plans are available')
        else:
            for i, plan in enumerate(my_task ,start = 0):
                print(f'{i}.{my_task[i]}')
    elif choice =='3':
        #removing plan from the list
        if len(my_task) ==0:
            print('No plans to remove')
        else:
            for i,plan in enumerate(my_task,start = 0):
                print(f'{i}.{my_task[i]}')
                
            task_num = int(input("Enter task number to remove: "))
            if 0 <= task_num <= len(my_task):
                removed_task = my_task.pop(task_num )
                print(f"Removed task: {removed_task}")
            else:
                print("Invalid task number!")

    elif choice =='4':
        #exiting from to do list
        print('Existing TO-DO List')
        break
    else:
        print('Invalid choice! Enter choice between 1-4')