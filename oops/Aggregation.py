class Salary:
    
    def __init__(self,salary,bonus):
        self.salary = salary
        self.bonus = bonus
        
    def annual_salary(self):
        total = (self.salary*12)+self.bonus
        return total
    
    
class Employee:
    
    def __init__(self,name,email,salary):
        self.name = name
        self.email=email
        self.salary = salary
        
    def display_info(self):
        print(self.name, self.email,self.salary.annual_salary())
        

s = Salary(5000,3000)
e1 = Employee("abc","abc@gmail.com",s)
e1.display_info()