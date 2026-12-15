print("Welcome to the data analyzer and transformer program")

while True:
    print(''' Main Menu
          1.Input Data
          2.Display Data Summary
          3.Calculate Factprial 
          4.Filter Data by Threshold 
          5.Sort Data 
          6.Display Dataset Statistics
          7.Exit Program''')

    choice =input("please enter your choice:")
    
    if choice =="1":
        values = input("Enter number separated by spaces:")
        data = list(map(int,values.split()))
        print("data stored Successfully!")
        
    elif choice =="2":
        print("Total element:",len(data))
        print("minimum:",min(data))
        print("maximum:",max(data))
        print("sum:",sum(data))
        print("average:",sum(data)/len(data))
     
    elif choice == "3":
        def factorial(a):
            if a<=1:
                return 1
            return a * factorial(a-1)
        
        a = int(input("enter a number to factorial:"))
        print("factorial of",a,"is:",factorial(a))
             
    elif choice == "4":
        threshold = int(input("Enter a threshold value to filter out data:"))
        result = list(filter(lambda x: x>=threshold,data))   
        print("filtered  data:",result)
        
    elif choice == "5":
        print("choose sorting option:")
        print("1.ascending")
        print("2.descending")
        
        option = input("enter your choice: ")
        if option == "1":
            data.sort()
            print("Sorted data in Ascending Order:",data)

        elif option == "2":
            data.sort(reverse=True)
            print("Sorted data in Descending Order:",data)

        else:
            print("Invalid choice!")

    elif choice == "6":
        print("Dataset Statistics:")
        print("minimum:",min(data))
        print("maximum:",max(data))    
        print("sum:",sum(data))
        print("average:",sum(data)/len(data))

    elif choice == "7":
        print("Thank you for using the program.")
        break

    else:
        print("Invalid Choice!")
         
        