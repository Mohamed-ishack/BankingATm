from Banking import *
from ATMUsers import *
class Main:
    def chooseAccount(self):
        while True:
            print("1.Savings Account")
            print("2.Current Account")
            print("3.Display User Details")
            print("4.ATM create")
            print("5.Use ATM")
            print("6.Exit")
            try:
                choice = int(input("Enter your choice"))
            except ValueError:
                print("Please enter valid input")
            if choice == 1:
                s = SavingsAccount()
                s.create_account()
            elif choice == 2:
                c = CurrentAccount()
                c.create_account()
            elif choice == 3:
                b = Banking()
                b.displayUserDetails()
            elif choice == 4:
                atm = ATM()
                atm.create_atm_user()
            elif choice == 5:
                atm = ATM()
                atm.atm_features()
            elif choice == 6:
                break
            else:
                print("Invalid Choice")

start = Main()
start.chooseAccount()
