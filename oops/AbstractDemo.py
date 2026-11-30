from abc import ABC,abstractmethod

class Abs(ABC):
    
    @abstractmethod
    def test(self):
        pass
    
    def display(self):
        print("display calling")
    
    
class AbsImpl(Abs):
    
    def test(self):
        print("Test calling")
    
# a  =Abs()
# a.test()

abs = AbsImpl()
abs.test()
abs.display()