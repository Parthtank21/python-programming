class Account:
    def __init__(self, acc_no, balance):
        self.acc_no = acc_no
        self.balance = balance

    def debit(self, amount):
        self.balance = self.balance - amount
        print("Debited", amount, "from account")
        self.print_balance()

    def credit(self, amount):
        self.balance = self.balance + amount
        print("Credited", amount, "from account")
        self.print_balance()
    
    def print_balance(self):
        print("Account balance is:", self.balance)


acc = Account(1234, 10000)
acc.print_balance()
acc.debit(5000)
acc.credit(1000)