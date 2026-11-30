# class Demo:
    
#     i = 10
#     def __init__(self):
#         print("Demo init calling")
        
#     def __str__(self):
#         return str(self.i)
        
# d  =Demo()
# print(d)


# class Sample:
    
#     def __init__(self,a,b):
#         self.a = a
#         self.b = b
        
#     def __eq__(self, value):
#         return self.a==value.a and self.b==value.b
        

# s1= Sample(10,20)
# s2 = Sample(10,20)
# print(s1==s2)


class Run:
    
    def __init__(self,a):
        self.a=a
        
    def __len__(self):
        return len(self.a)
        
    def __getitem__(self, key):
        return self.a[key]
    
    def __setitem__(self, key, value):
        self.a[key] =value
        
    def __str__(self):
        return str(self.a)
        
r  =Run([10,20,30,40,50])
print(len(r))
print(r[1])
r[1]=1000
print(r)