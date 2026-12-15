print("Employee Management System")

class Person:
    def __init__(self,name,age):
        self.name = name
        self.age = age
    
    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)
        
class Employee(Person):
    def __init__(self,name,age,emp_id,salary):
        super().__init__(name,age)
        self.emp_id = emp_id
        self.salary = salary

    def display(self):
        super().display()
        print("Employee ID:", self.emp_id)
        print("Salary:", self.salary) 
        
class Manager(Employee):
    def __init__(self,name,age,emp_id,salary,department):
        super().__init__(name,age,emp_id,salary)   
        self.department = department
        def display(self):
            super().display()
            print("Department:",self.department)
            
class Developer(Employee):
    def __init__(self,name,age,emp_id,salary,language):
        super().__init__(name,age,emp_id,salary)
        self.language = language
        def display(self):
            super().display()
            print("Language:",self.language)
            
person = None # type: ignore
employee = None # type: ignore
manager = None # type: ignore



while True:
    print(''' Choose a operation:
          1.Create a Person
          2.Create an Employee
          3.Create a Manager
          4.Show Details
          5.Exit''')
    
    choice = input("Enter your choice: ")
    
    if choice == '1':
        name = input("Enter name: ")
        age = int(input("Enter age: "))
        person = Person(name,age)
        print(f"Person created with name:{person.name} and age:{person.age}.")
        
    elif choice == '2':
        name = input("Enter name: ")
        age = int(input("Enter age: "))
        emp_id = input("Enter employee ID: ")
        salary = float(input("Enter salary: "))
        employee = Employee(name,age,emp_id,salary)
        print(f"Employee created with name:{employee.name}, age:{employee.age}, employee ID:{employee.emp_id} and salary:{employee.salary}.")    
    
    elif choice == '3':
        name = input("Enter name: ")
        age = int(input("Enter age: "))
        emp_id = input("Enter employee ID: ")
        salary = float(input("Enter salary: "))
        department = input("Enter department: ")
        manager = Manager(name,age,emp_id,salary,department)
        print(f"Manager created with name:{manager.name}, age:{manager.age}, employee ID:{manager.emp_id}, salary:{manager.salary} and department:{manager.department}.")                         
              
    elif choice == '4':
        print('''Choose detail to show:
              1.Person 
              2.Employee
              3.Manager''')
        
        option = input("Enter your choice: ")
        
        if option == '1' and person is not None:
            person.display()
        elif option == '2' and employee is not None:
            employee.display()
        elif option == '3' and manager is not None:
            manager.display()     
        else:
            print("data not available.")
        
    elif choice == '5':
        print("Bye")
        break    
    else:
        print("Invalid choice.Please try again.")        