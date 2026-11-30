class bank:
    def __init__(self,acc_no,bal):
        self.acc_no = acc_no
        self.bal = bal

    def deposite(self,amount):
        self.bal = bal+ amount
        print("balance = ",self.bal)

acc_no = 3721
bal = 1000000
amount = 500
b1 = bank(acc_no,bal)
b1.deposite(amount)