#Take input for the studentthat he can  attend  the  exam or not
medical_cause = input("Did you had any medical cause for not attending the exam? (yes/no): ")

# Takes an input of the attendance

attendance = int(input("Enter your attendance percentage: "))

#checking the user input predicting output accordingly 

if medical_cause == "yes":
    print("You are allowed to attend the exam.")
else:
    if attendance >= 75:
        print("You are allowed to attend the exam.")
    else:
        print("You are not allowed to attend the exam.")