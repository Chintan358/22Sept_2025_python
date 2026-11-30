from abc import ABC, abstractmethod
class Account(ABC):
    
    balance=0
    @abstractmethod
    def deposite(self,amount):
        pass
    
    @abstractmethod
    def withdrow(self,amount):
        pass
    
    def get_balance(self):
        print(f"current balance is : {self.balance}")
    
class Saving(Account):
    
    def deposite(self, amount):
        self.balance+=amount
        
    def withdrow(self, amount):
        if amount>self.balance:
            print("Insufficent amount")
        else:
            self.balance-=amount
            
class Loan(Account):
    
    def deposite(self, amount):
        if amount>self.balance:
            k = amount-self.balance
            print(f"Your amount left after load clearance : {k}")
            self.balance=0
        else:
            self.balance-=amount
    
    def withdrow(self, amount):
        self.balance+=amount
 
          
            
# s = Saving()
# s.get_balance()
# s.deposite(5000)
# s.deposite(2000)
# s.get_balance()
# s.withdrow(15000)
# s.get_balance()


l = Loan()
l.get_balance()
l.withdrow(8000)
l.deposite(15000)
l.get_balance()