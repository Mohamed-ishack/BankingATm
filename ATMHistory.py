import csv
import os
class TransactionHistory:
    def stored_depositHistory(self,history_details):
        try:
            FILENAME = "TransactionHistory.csv"
            file_exists = os.path.exists(FILENAME)
            is_empty = not file_exists or os.path.getsize(FILENAME) == 0
            with open(FILENAME,"a",newline="",encoding="utf-8") as f:
                writer = csv.writer(f)
                if is_empty:
                    writer.writerow([
                        "USER_ID",
                        "TRANSACTION_ID",
                        "USER_NAME",
                        "TRANSACTION_AMOUNT",
                        "TRANSACTION_TYPE",
                        "TRANSACTION_TIME"
                    ])
                for user_id,details in history_details.items():
                    writer.writerow([
                        user_id,
                        details['Transaction Id'],
                        details['User Name'],
                        details['Transaction Amount'],
                        details['Transaction Type'],
                        details['Transaction Time']
                    ])
            print("Transaction History saved successfully..")
            return True
        except(KeyError,OSError,ValueError) as e:
            print("Error : ",e)
            return False

    def load_transaction_history(self):
        try:
            FILENAME = "TransactionHistory.csv"
            load_transaction_history = {}
            with open(FILENAME,"r",newline="",encoding="utf-8") as f:
                get_transaction_history = csv.DictReader(f)

                for data in get_transaction_history:
                    user_id = data['USER_ID']
                    if user_id not in load_transaction_history:
                        load_transaction_history[user_id] = []
                    
                    load_transaction_history[user_id].append({
                        "Transaction Id":data['TRANSACTION_ID'],
                        "User Name":data['USER_NAME'],
                        "Transaction Amount":data['TRANSACTION_AMOUNT'],
                        "Transaction Type":data['TRANSACTION_TYPE'],
                        "Transaction Time":data['TRANSACTION_TIME']
                    })
            print("Transaction History Data Loaded Successfully!")
            return load_transaction_history

                
        except FileNotFoundError as e:
            print("Transaction history file not found")
            return {}
        except (ValueError, KeyError, OSError) as e:
            print("File reading error : ",e)
            return {}