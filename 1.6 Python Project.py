print("jacmun3736's Spreadsheet Automation Menu")
from datetime import datetime

running = bool(True)
while running:
    print("Menu Options: ")
    print("1. Input Data")
    print("2. View Current Data")
    print("3. Generate Report")
    #The next line retrieves the inputted option and stores
    #into the variable called "option"
    option = int(input("Please enter an option: "))
    if option==1:
        print("Chosen Option: Input Data")
        print(datetime.now())
        running = False
    elif option==2:
        print("Chosen Option: View Current Data")
        print(datetime.now())
        running = False
    elif option==3:
        print("Chosen Option: Generate Report")
        print(datetime.now())
        runing = False
    else:
        print(f'The option of {option} is invalid. Try again.')
