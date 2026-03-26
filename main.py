class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance
    
    def deposit(self,amount):
        return f"У пользователя: {self.owner} пополнение на сумму: {self.balance + amount} сом"
    def withdraw(self,amount):
        return f"У пользователя: {self.owner} списание на сумму: {self.balance - amount} сом"

user1 = BankAccount("Крутышка", 20)
print(user1.deposit(20))
print(user1.withdraw(20))