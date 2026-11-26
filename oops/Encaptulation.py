class Demo:
    
    __id=10
    
    def set(self,id):
        self.__id=id

    def get(self):
        print(self.__id)
        
d = Demo()
d.set(100)
d.get()