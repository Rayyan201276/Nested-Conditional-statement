print("Select your ride: ")
print("1. Car")
print("2. Bike")        
#take input of number 1 or 2
#Select your ride 
choice = int(input("Enter your choice: "))
#User entering option 1
if(choice ==1): #Condition 1 outer if statement
    print("what type of bike do you want?")
    print("1. Honda\n")
    print("2. Yamaha\n")

    #Condition for selecting the type of bike 
    choice2=int(input("Enter your choice2: "))
    if choice2==1: #inner if statement
        print("you have selected Honda")
    else:
        print("you have selected Yamaha")
        #User entering option 2
elif(choice == 2): #Outer elif statement
    print("what type of car do you want?")
    print("1. Toyota\n")
    print("2. BMW\n")

    #Condition for selecting the type of car 
    choice3=int(input("Enter your choice3: "))
    if choice3==1: #inner if statement
        #Condition for selecting the type of car
        print("you have selected Toyota")
    else:
        print("you have selected BMW")

else: #outer else statement
    print("Invalid choice")
