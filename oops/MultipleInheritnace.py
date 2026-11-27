class A:
    
    def __init__(self,id):
        self.id=id
    
    def display(self):
        print("Hello")
        

class B:
    
    def __init__(self,name,email):
            self.name=name
            self.email=email
        
    def sample(self):
            print(self.name,self.email)
            
    def display(self):
            print("Hii")
    
class C(B,A):
    
   def __init__(self, name, email):
        super().__init__(name, email)
       
        

c = C("abc","abc@gmail.com")
c.display()
c.sample()