print(" welcome to the Student Data Organizer")
 
student=[]
while(True):
    print(''' Select an option:
            1.Add Student
            2.Display All Student
            3.Update Student 
            4.Delete Student
            5.Display Subjects Offered
            6.Exit''')
    enterYourChoice = int(input("Enter Your Choice"))
    class userinput:
        ...

    if(enterYourChoice ==1):
        studentId = int(input("Student ID"))
        Name =input("Name: ")
        Age = input("Age: ")
        Grade= input("Grade: ")
        Dob=input("Date of Birth (DD-MM-YYY)")
        Subject= input("Subject (comma-separated): ")
        identity_tuple =(studentId, Dob)
        studentdic= {
            "studentIdentity":identity_tuple,
            "name":Name,
            "age":Age,
            "grade":Grade,
            "dob":Dob,
            "subject":set(Subject.split(","))
        }
        student.append(studentdic)
        print("Student added successfully")
        
    elif(enterYourChoice==2):
        for i in student:
            print(f"Student ID: {i['studentid']} | Name:{i['name']}  | Age:{i['age']}  | Grade:{i['grade']}  | DOB:{i['dob']} | Subjects:{i['subjects']}")
    elif(enterYourChoice==3):
        userinputstdID=int(input("Enter Student ID to Update: "))
        for i in student:
            if(i['studentid']==userinputstdID):
                print('''
                      1. Update Name 
                      2. Update Age 
                      3. Update Grade
                      4. Update Subjects
                      ''')
                updatechoice=input("what do you want to update? : ")
                if updatechoice == "1":
                    i['name'] = input("Enter new name: ")
                elif updatechoice == "2":
                    i['age']= input ("Enter new age:")
                elif updatechoice == "3":
                    i['grade'] = input("Enter new grade:")
                elif updatechoice == "4":
                    subject = input("Enter new Subject (comma-separated):")
                    i['subject']= set(subject.split(","))
                else:
                    print("Invalid choice")
                    break
                print("student information updated successfully!")
                break
            else:
               print("student ID not found!")
               
    elif(enterYourChoice==4):
        stdID = int(input("Enter Student ID to Delete: "))
        for i in student:
            if i["studentIdentity"] == stdID:
                student.remove(i)
                print("Student deleted successfully")
                break
        else:
            print("Student ID not found!")
    
    elif(enterYourChoice==5):
        for i in student:
            print(f"student id {i['studentid']} | Subject offered: {i['subjects']}")
          
    elif(enterYourChoice==6):
        print("Thank you for  using Student Data Oraganizer!")    
        break
    else:
        print("Invalid choice,please try again.")          
                    
                    
             