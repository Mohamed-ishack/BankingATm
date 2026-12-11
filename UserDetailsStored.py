import csv
import os
class CSVFileStored:
    def stored_data(self,user_details):
        try:
            FILENAME = "UserDetails.csv"
            file_exists = os.path.exists(FILENAME)
            is_empty = not file_exists or os.path.getsize(FILENAME) == 0
            with open(FILENAME,"a",newline="",encoding="utf-8") as f:
                writer = csv.writer(f)
                if is_empty:
                    writer.writerow([
                        "USER_ID",
                        "BANK_NAME",
                        "USER_NAME",
                        "ACCOUNT_NO",
                        "AADHAR_NO",
                        "MOBILE_NO",
                        "ATM_OPEN_ID",
                        "ACCOUNT_BALANCE",
                        "ACCOUNT_TYPE",
                        "INTEREST_RATE",
                        "INTEREST_AMOUNT",
                        "ATM_PIN",
                        "ATM_STATUS"
                    ])

                for user_id,details in user_details.items():
                    writer.writerow([
                        user_id,
                        details['Bank Name'],
                        details['User Name'],
                        details['Account No'],
                        details['Aadhar No'],
                        details['Mobile No'],
                        details['ATM Open Id'],
                        details['Balance'],
                        details['Account Type'],
                        details['Interest Rate'],
                        details['Interest Amount'],
                        details['ATM Pin'],
                        details['ATM Status']
                    ])
                print("User data stored successfully!....")

        except(KeyError,OSError,ValueError) as e:
            print("Error : ",e)
    def load_user(self):
        try:
            FILENAME = "UserDetails.csv"
            loaded_user_detail = {}
            with open(FILENAME,'r') as f:
                get_user = csv.DictReader(f)

                for data in get_user:
                    user_id = data['USER_ID']
                    if user_id not in loaded_user_detail:
                        loaded_user_detail[user_id] = {}
                    loaded_user_detail[user_id] = {
                        "Bank Name":data['BANK_NAME'],
                        "User Name":data['USER_NAME'],
                        "Account No":data['ACCOUNT_NO'],
                        "Aadhar No":data['AADHAR_NO'],
                        "Mobile No":data['MOBILE_NO'],
                        "ATM Open Id":data['ATM_OPEN_ID'],
                        "Balance":data['ACCOUNT_BALANCE'],
                        "Account Type":data['ACCOUNT_TYPE'],
                        "Interest Rate":data['INTEREST_RATE'],
                        "Interest Amount":data['INTEREST_AMOUNT'],
                        "ATM Pin":data['ATM_PIN'],
                        "ATM Status":data['ATM_STATUS']
                    }
                print("User data loaded successfully!...✅")
        except FileNotFoundError as e:
            print("File is missing : ",e)
        except (ValueError, KeyError, OSError) as e:
            print("File reading error : ",e)
        return loaded_user_detail

    def update_users(self,user_id,update_details):
        try:
            FILENAME = "UserDetails.csv"
            with open(FILENAME,"r",newline="", encoding="utf-8") as f:
                reader = csv.DictReader(f)
                rows = list(reader)
                fieldnames = reader.fieldnames

                if not fieldnames:
                    print("CSV Header not found")
                    return False
                user_found = False

                for row in rows:
                    if row['USER_ID'] == user_id:
                        row.update({
                            "ACCOUNT_BALANCE":update_details['Balance'],
                            "ATM_PIN":update_details['ATM Pin'],
                            "ATM_STATUS":update_details['ATM Status']
                        })
                        user_found = True
                if not user_found:
                    print("User Not found in CSV")
                    return False
                with open(FILENAME,"w",newline="",encoding="utf-8") as f:
                    writer = csv.DictWriter(f, fieldnames=fieldnames)
                    writer.writeheader()
                    writer.writerows(rows)
                print("ATM PIN updated successfully!")
                return True
        except (OSError, KeyError, ValueError) as e:
            print("Update Error:", e)
            return False

