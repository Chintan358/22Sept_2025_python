class Pen:
    
    def __init__(self,price, color, company):
        self.price=price
        self.color=color
        self.company=company
        
    def display(self):
        print(self.price,self.color,self.company)
        
class Notebook(Pen):
    
    def __init__(self, price, color, company,pages):
        super().__init__(price, color, company)
        self.pages=pages
       
    
    def display(self):
            print(self.price,self.color,self.company,self.pages)
    
        
p = Pen(10,"RED","Cello")
p.display()

n = Notebook(100,"Whilte","Classmate",1000)
n.display()