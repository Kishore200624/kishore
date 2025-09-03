class Bank:
    b_name="SBI"
    b_loc="Madipakkam"
    def __init__(self,name,ph_no,acc_no,pin):
        self.name=name
        self.ph_no=ph_no
        self.acc_no=acc_no
        self.pin=pin
        self.bal=1000
class ATM(Bank):
    @staticmethod
    def get_pin():
        pin=int(input("enter the pin:"))
        return pin
    def check_bal(self):
        pin=self.get_pin()
        if pin==self.pin:
            print(f"available amount Rs:{self.bal}")
        else:
            print("invalid pin")
    def deposit(self):
        pin=self.get_pin()
        if pin==self.pin:
            amt=int(input("enter the amount:"))
            self.bal+=amt
            print(f"amount is deposited Rs:{self.bal} ")
    def withdraw(self):
        pin=self.get_pin()
        if pin==self.pin:
            amt=int(input("enter the amount:"))
            if amt<=self.bal:
                self.bal-=amt
                print(f"the withdraw amount is Rs:{amt}")
            else:
                print("invailed balance")
        else:
            print("Invalid pin")
c1=ATM('Kishore','9597620893','887',1234)
c1.check_bal()
c1.deposit()
c1.withdraw()

