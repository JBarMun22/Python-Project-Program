print("jacmun3736's Spreadsheet Automation Menu")
from datetime import datetime

running = bool(True)
now = datetime.now()
options = (["Option 1: Input Data", "Option 2: View Current Data", "Option 3: Generate Report"])
while running:
    print("Please choose the following options: ")
    for option in options:
        print(option)
    choice=int(input("Please enter your option: "))
    if choice == 1:
        print(f'You chose Option 1: Input Data!')
        print(now)
        running = False
    elif choice == 2:
        print(f'You chose Option 2: View Current Data!')
        print(now)
        running = False
    elif choice == 3:
        print(f'You chose Option 3: Generate Report!')
        print(now)
        running = False
    else:
        print("Invalid choice. Please use a number between 1 and 3.")
