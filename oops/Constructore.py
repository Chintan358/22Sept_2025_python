class User:
    
    Clg = "ABCD"
    def __init__(self,name,email):
        self.name = name
        self.email=email
        
    def display(self):
        print(self.name,self.email,self.Clg)
    
    @classmethod
    def test(cls):
        print(cls.Clg)
        
    @staticmethod
    def sample():
        print("Static calling")
        
    
User.Clg="XYZ"

u = User("Harish","harish@gmail.com")
u.display()

u1 = User("Qaid","qaid@gmail.com")
u1.display()

u2 = User("Krishna","krishna@gmial.com")
u2.display()

User.test()

User.sample()