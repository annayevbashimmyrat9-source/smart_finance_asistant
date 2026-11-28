import json
from models import Transaction

FILE_NAME = 'transaction.json'

def save_transactions(transaction_list):
    data_to_save =[]
    for item in transaction_list:
        data_to_save.append(item.to_dict())

    with open (FILE_NAME, 'w', encoding='utf-8') as file:
        json.dump (data_to_save, file,indent=4)

def load_transaction():
    loaded_list =[]
    try:
        with open(FILE_NAME, 'r',encoding='utf-8') as file:
            raw_data = json.load(file)
            for item in raw_data:
                trans = Transaction(
                    item['trans_type'],
                    item['category'],
                    item['amount'],
                    item['description'],
                    item['date']
                )
                loaded_list.append(trans)
    except FileNotFoundError:
            pass

    return loaded_list
