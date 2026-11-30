class Parent:
    
    def display(self):
        print("Parent display calaing")
        
class Child(Parent):
    
    def display(self):
        print("Child display calling")
        super().display()


c = Child()
c.display()