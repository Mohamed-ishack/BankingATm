from UserDetailsStored import CSVFileStored
from ATMHistory import TransactionHistory
import uuid
import datetime
import random
import re
class ATM:
    def __init__(self):
        self.csv_get_user = CSVFileStored()
        self.user_details = self.csv_get_user.load_user()

        self.csv_history = TransactionHistory()
        self.history_details = self.csv_history.load_transaction_history()

    def create_atm_user(self):
        user_id = input("Enter your user id : ").strip()
        atm_id = input("Enter your ATM ID : ").strip()
        if user_id in self.user_details:
            verified_atm_id = self.user_details[user_id]['ATM Open Id']
            access_atm = self.user_details[user_id]['ATM Status']
            access_atm = 'ACCESS GRANDED'
            if atm_id == verified_atm_id:
                mobile_no = input("Enter your mobile no : ")
                if not re.fullmatch(r'\d{10}',mobile_no):
                    print("Mobile number must be 10 digit")
                    return
                linked_mobile_no = self.user_details[user_id]['Mobile No']
                if mobile_no == linked_mobile_no:
                    self.__otp = random.randint(1000,9999)
                    print(f"Your OTP is {self.__otp}")
                    try:
                        self.__current_opt = int(input("Enter received otp : "))
                    except ValueError:
                        print("OTP must be a number")
                    if self.__current_opt == self.__otp:
                        atm_pin = input("CREATE YOUR ATM PIN ONLY 4 DIGIT : ")
                        if not re.fullmatch(r'\d{4}',atm_pin):
                            print("ATM must be a 4 digit number")
                            return
                        confirm_pin = input("CONFIRM PIN : ")
                        if confirm_pin ==  atm_pin:
                            self.user_details[user_id].update({
                                "ATM Pin":confirm_pin,
                                "ATM Status":access_atm
                            })
                            success = self.csv_get_user.update_users(user_id,self.user_details[user_id])

                            if success:
                                print("ATM Pin added successfully")

                            print("data added successfully....")
                        else:
                            print("Failed")
                    else:
                        print("Invalid otp")
                else:
                    print("This number is not linked in your account")
            else:
                print("ATM pin is incorrect")
        else:
            print("User not found")
    def displayTransactionDetails(self):
            user_id = input("Enter your user id : ").strip()
            if user_id not in self.history_details:
                print("No Transaction history found")
                return
            transactions = self.history_details[user_id]

            print("\n------TRANSACTION HISTORY--------")
            for data in transactions:
                print("-"*40)
                print("TRANSACTION ID     :", data['Transaction Id'])
                print("USER NAME          :", data['User Name'])
                print("TRANSACTION AMOUNT :", data['Transaction Amount'])
                print("TRANSACTION TYPE   :", data['Transaction Type'])
                print("TRANSACTION TIME   :", data['Transaction Time'])
                print("-"*40)
    def atm_features(self):
        try:
            user_id = input("Enter your user id : ").strip()
            if user_id not in self.user_details:
                print("User Not Found")
                return
            user_data = self.user_details[user_id]
            access_atm = user_data['ATM Status']
            if access_atm == 'ACCESS GRANDED':
                user_name = user_data['User Name']
                print("----ATM MENU-----")
                print("1.Deposit \n2.Withdraw \n3.Balance Enquire \n4.Change Pin \n5.Transaction History")
                choice = int(input("Enter your choice : "))
                transaction_id = "TRNX-"+uuid.uuid4().hex[:12].upper()
                transaction_time = datetime.datetime.now()
                if choice == 1:
                    amount = input("Enter your amount").strip()
                    user_balance = self.user_details[user_id]['Balance']
                    balance = int(user_balance)

                    if not re.fullmatch(r'\d+',amount):
                        print("Please enter number")
                        return
                    if int(amount) <= 0:
                        print("Negative Value not allowed")
                        return
                    if int(amount) > 30000:
                        print("Please Deposit Amount Lessthen < 30000 ")
                        return
                    atm_pin = input("Enter your 4 Digit pin : ").strip()
                    confirmation_pin = user_data['ATM Pin']
                    if atm_pin == confirmation_pin:
                        balance += int(amount)
                        self.user_details[user_id]['Balance'] = balance

                        success = self.csv_get_user.update_users(user_id,user_data)
                        if not success:
                            print("Balance Update Failed!...")
                            return
                        self.history_details[user_id] = {
                            "Transaction Id":transaction_id,
                            "User Name":user_name,
                            "Transaction Amount":amount,
                            "Transaction Type":'DEPOSIT',
                            "Transaction Time":transaction_time
                        }
                        history_success = self.csv_history.stored_depositHistory({user_id:self.history_details[user_id]})
                        if history_success:
                            print("Deposit Process Successfully!...")
                    else:
                        print("Invalid Pin")
                elif choice == 2:
                    amount = input("Enter your amount").strip()
                    user_balance = self.user_details[user_id]['Balance']
                    balance = int(user_balance)

                    if not re.fullmatch(r'\d+',amount):
                        print("Please enter number")
                        return
                    if int(amount) <= 0:
                        print("Negative Value not allowed")
                        return
                    if int(amount) > 30000:
                        print("Please Deposit Amount Lessthen < 30000 ")
                        return
                    if int(amount) > balance:
                        print("INSUFFICIENT AMOUNT")
                        return
                    atm_pin = input("Enter your 4 Digit pin : ").strip()
                    confirmation_pin = user_data['ATM Pin']
                    if atm_pin == confirmation_pin:
                        balance -= int(amount)
                        self.user_details[user_id]['Balance'] = balance

                        success = self.csv_get_user.update_users(user_id,user_data)
                        if not success:
                            print("Balance Update Failed!...")
                            return

                        self.history_details[user_id] = {
                            "Transaction Id":transaction_id,
                            "User Name":user_name,
                            "Transaction Amount":amount,
                            "Transaction Type":'WITHDRAW',
                            "Transaction Time":transaction_time
                        }
                        history_success = self.csv_history.stored_depositHistory({user_id:self.history_details[user_id]})
                        if history_success:
                            print("Withdraw Process Successfully!...")
                    else:
                        print("Invalid Pin")
                elif choice == 3:
                    atm_pin = input("Enter your 4 Digit pin : ").strip()
                    confirmation_pin = user_data['ATM Pin']
                    if atm_pin == confirmation_pin:
                        print("BALANCE : ",user_data['Balance'])
                    else:
                        print("Invalid Pin")
                elif choice == 4:
                    try:
                        mobile_no = input("Enter your mobile no : ")
                        print(user_data)
                        stored_num = user_data['Mobile No']
                        if mobile_no != stored_num:
                            print("Invalid Mobile Number")
                            return
                        otp = random.randint(1000,9999)
                        print("You Received a OTP : ",otp)
                        get_otp = int(input("Enter Your OTP : "))
                        if get_otp == otp:
                            old_pin = input("Enter your old pin : ")
                            atm_pin = user_data['ATM Pin']
                            if old_pin == atm_pin:
                                new_pin1 = input("Enter Your New 4 Digit Pin : ")
                                if not re.fullmatch(r'\d{4}',atm_pin):
                                    print("ATM must be a 4 digit number")
                                    return
                                confirmation_new_pin = input("Enter Confirm Pin : ")
                                if new_pin1 == confirmation_new_pin:
                                    self.user_details[user_id]['ATM Pin'] = confirmation_new_pin
                                    self.csv_get_user.update_users(user_id,user_data)
                                    print("Pin Number Changed Successfully!....")
                                else:
                                    print("Your confirmation pin is incorrect")
                            else:
                                print("Your ATM Pin is incorrect")
                        else:
                            print("Invalid OTP")
                    except ValueError:
                        print("Please enter valid mobile number")
                elif choice == 5:
                    self.displayTransactionDetails()
                else:
                    print("Invalid choice")
            else:
                print("You dont have an ATM Access Please Create Your ATM Access")
        except ValueError:
            print("Please enter valid choice")