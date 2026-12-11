import re
import random
import uuid
from UserDetailsStored import CSVFileStored
from abc import ABC, abstractmethod
class Banking(ABC):
    
    def __init__(self):
        self.csv_storage = CSVFileStored()
        self.bank_name = "SBI"
        self.user_details = self.csv_storage.load_user()

    @abstractmethod
    def calculate_interest(self,balance):
        pass
    @property
    def bank_name(self):
        return self._bank_name
    @bank_name.setter
    def bank_name(self,value):
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Bank Name Must Be Non Empty String")
        self._bank_name = value.strip()

    def createAccount(self):
        print("3333")
        self.__user_name = input("Enter Your Name : ").strip()
        if not re.fullmatch(r'[A-Za-z. ]+',self.__user_name):
            print(f"{self.__user_name} dont use number")
            return
        self.__age = input("Enter your age : ").strip()
        if not re.fullmatch(r'\d{2}',self.__age):
            print(f"{self.__age} must be a 2 digit number")
            return
        self.age = int(self.__age)
        if not 18 <= self.age <= 100:
            print("Age must be between 18 to 100")
            return
        self.__aadhar_no = input("Enter your aadhar no : ").strip()
        if not re.fullmatch(r'\d{12}',self.__aadhar_no):
            print(f"{self.__aadhar_no} must be 12 digits")
            return
        self.__mobile_no = input("Enter your mobile no : ").strip()
        if not re.fullmatch(r'\d{10}',self.__mobile_no):
            print(f"{self.__mobile_no} must be 10 digits")
            return
        self.__generate_otp = random.randint(1000,9999)
        print(f"Your OTP is : {self.__generate_otp}")
        try:
            self.__otp = int(input("Enter your otp : "))
        except ValueError:
            print("Invalid OTP")
            return
        if self.__otp != self.__generate_otp:
            print("Your OTP Verification Failed...")
            return
        self._user_id = self.__user_name[:5] + uuid.uuid4().hex[:12].upper()
        self.__account_no = random.randint(100000000000,999999999999)
        self.__atm_open_id = "ATM" + uuid.uuid4().hex[:12].upper()
        try:
            self.__balance = int(input("Enter your initial balance : "))

            if self.__balance < 0:
                print("Your Balance is negative")
                return
        except ValueError:
            print("Please Enter a valid balance")
            return

        self.user_details[self._user_id] = {
            'Bank Name':self.bank_name,
            'User Name':self.__user_name,
            'Account No':self.__account_no,
            'Aadhar No':self.__aadhar_no,
            'Mobile No':self.__mobile_no,
            'ATM Open Id':self.__atm_open_id,
            'Balance':self.__balance
        }
        return self._user_id

    def displayUserDetails(self):
        user_id = input("Enter your user id : ").strip()
        if user_id in self.user_details:
            data = self.user_details[user_id]
            user_name = data['User Name']
            account_num = data['Account No']
            mobile_no = data['Mobile No']
            aadhar_no = data['Aadhar No']
            balance = data['Balance']
            account_type = data['Account Type']
            interest_rate = data['Interest Rate']
            interest_amount = data['Interest Amount']

            print("User Name",user_name)
            print("Account Number",account_num)
            print("Mobile No",mobile_no)
            print("Aadhar No",aadhar_no)
            print("Balance",balance)
            print("Account Type",account_type)
            print("Interest Rate",interest_rate)
            print("Interest Amount",interest_amount)
        else:
            print("User id not found")

class SavingsAccount(Banking):
    def calculate_interest(self,balance):
        interest_rate = 20 / 100
        interest = balance * interest_rate
        return interest_rate ,interest
    def create_account(self):
        print("111111")
        user_id = super().createAccount()
        print("22222")
        if user_id is None:
            return
        print("44444")
        balance = self.user_details[user_id]['Balance']
        interest_rate,interest = self.calculate_interest(balance)
        self.user_details[user_id].update({
            'Account Type':'SAVINGS',
            'Interest Rate':interest_rate,
            'Interest Amount':interest,
            'ATM Pin':'',
            'ATM Status':'NO ACCESS'
        })
        print("55555")
        # print(self.user_details[user_id])
        # print(self.user_details[user_id].keys())
        self.csv_storage.stored_data({user_id:self.user_details[user_id]})
        print("Savings Account created successfully : ")
        
    
class CurrentAccount(Banking):
    def calculate_interest(self,balance):
        interest_rate = 0
        interest = balance * interest_rate
        return interest_rate ,interest
    def create_account(self):
        user_id = super().createAccount()
        if user_id is None:
            return
        balance = self.user_details[user_id]['Balance']
        interest_rate,interest = self.calculate_interest(balance)
        self.user_details[user_id].update({
            'Account Type':'CURRENT',
            'Interest Rate':interest_rate,
            'Interest Amount':interest,
            'ATM Pin':'',
            'ATM Status':'NO ACCESS'
        })
        self.csv_storage.stored_data({user_id:self.user_details[user_id]})
        print("Current Account created successfully : ")

