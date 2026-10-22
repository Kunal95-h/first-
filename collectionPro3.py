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
    if(enterYourChoice ==1):
        studentId = int(input("Student ID"))
        Name =input("Name: ")
        Age = input("Age: ")
        Grade= input("Grade: ")
        Dob=input("Date of Birth (DD-MM-YYY)")
        Subject= input("Subject (comma-separated): ")
        identity_tuple =(studentId, Dob)
        studentdic = {
            "studentIdentity":identity_tuple,
            "name":Name,
            "age":Age,
            "grade":Grade,
            "subject":set(Subject.split(","))
        }
        student.append