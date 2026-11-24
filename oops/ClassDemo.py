class Student:
    
    id = 10
    name="Qaid"
    email="abc@gmail.com"
    
    def display(self):
        print(self.id,self.name,self.email)
        print("display calling")
    
s = Student()
s.display()