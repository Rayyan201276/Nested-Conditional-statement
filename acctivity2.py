units = int(input("Enter the number of units that you have consumed: "))
if( units < 50):
    amount = units * 10.60
    surcharge = 25

#Checks for unit less than 100
elif(units <= 100):
    amount = 130 + ((units - 50) * 3.25)
    surcharge = 35
#Checks for unit less than or equal to 200
elif(units <= 200):
    amount = 130 + 162.5 + ((units - 100) * 5.26)
    surcharge = 45

#Check for all cases other than mentioned 
#When units consumed are more than 200
else:
    amount = 130 + 162.5 + 526 + ((units - 200) * 8.45)
    surcharge = 75

    #Calculate and display the total electricity bill
    #total amount = amount + surcharge

total = amount + surcharge
print("\nElectricity Bill = %.3f" % total +"BDT")
