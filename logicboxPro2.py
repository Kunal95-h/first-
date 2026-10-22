print(" welcome to the patten Generator amd number Analyzer") 

while(True):
    print('''Select an option:
              1. Generate a pattern 
              2. Analyze a range of Numbers
              3. Exit''')
    
    userInput =int(input("Enter your Option: "))
    if(userInput == 1):
        userInputRows =  int(input("Enter the Number of Rows: "))
        for i in range(userInputRows):
             for j in range(i+1):
                   print("*", end="")
             print()
    elif(userInput==2):
        inputStartRange = int(input("Enter the number to Start:"))
        inputEndRange = int(input("Enter the number to End:"))
        sum =0 
        for i in range(inputStartRange,inputEndRange+1):
            sum +=1 
            if(i%2==0):
                print(f"Number {i} is Even")
            else:
                print(f"Number {i} is Odd") 
        print(f"Sum of all Number from {inputStartRange} to {inputEndRange} is: {sum}")
    elif(userInput == 3):
        break 
    else:
        print("Invalid input")
print("Out of Loop")          
       
