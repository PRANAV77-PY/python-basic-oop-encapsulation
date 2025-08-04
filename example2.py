class Employee:
    def __init__(self,name,salary):
        self.__name = name
        self.__salary = salary

    def set_salary(self,new_salary):
        if new_salary > 0:
            self.__salary = new_salary
        else:
            print("invalid salary")

    def get_salary(self):
        return self.__salary 
    
#object create
emp = Employee('Vaibhav',60000)
emp.set_salary(75000)
print('Updated Salary',emp.get_salary())