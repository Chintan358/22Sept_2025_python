# Parent
class A:
    id = 10
    def display(self):
        print(self.id)
     
# Child   
class B(A):
    id = 100
    def run(self):
        print(self.id)
        
# class C(B):
    #multilevel
    
# class C(A):
    #hierarchcal
    
# class C(A,B):
    #multiple
    


b = B() 
b.display()
b.run()