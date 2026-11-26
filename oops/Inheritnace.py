class A:
    id = 10
    def display(self):
        print(self.id)
        
class B(A):
    id = 100
    def run(self):
        print(self.id)


b = B()
b.display()
b.run()