class Sample:
    
    id = 10
    _name="krishna"
    __email="krishna@gmail.com"
    def display(self):
        print(self.id,self._name,self.__email)
        
s = Sample()
print(dir(s))
s.id=50
# s._name="abc"
s._Sample__email="abc@gmail.com"
s.display()