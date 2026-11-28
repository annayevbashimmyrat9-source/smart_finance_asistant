class Transaction :
    def __init__( self,trans_type, category, amount, description, date):
        self.trans_type = trans_type    # 'income' or 'expense'
        self.category = category        # 'groceries' 'rent' , 'salary', etc.
        self.amount = float (amount)    # stored as a floating-point number
        self.description =description   # short note about the transaction
        self.date = date
    def get_summary (self):
        sign = "+" if self.trans_type.lower() == 'income' else "-"
        return f'[{self.date}] {self.category} ({self.description}): {sign}$ {self.amount:.2f}'

    def to_dict(self):
        return {
            'trans_type': self.trans_type,
            'category': self.category,
            'amount': self.amount,
            'description': self.description,
            'date': self.date
        }
