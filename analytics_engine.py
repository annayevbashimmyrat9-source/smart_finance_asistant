def calculate_summary (transaction_list):
    total_income =0.0
    total_expense = 0.0
    category_totals ={}
    for item in transaction_list:
        if item.trans_type.lower() == 'income':
            total_income += item.amount
        else:
            total_expense += item.amount
            current_val = category_totals.get(item.category,0.0)
            category_totals[item.category] = current_val + item.amount

    net_balance = total_income - total_expense
    return total_income,total_expense, net_balance, category_totals

def predict_next_expense (transaction_list):
    expenses = [item.amount for item in transaction_list if item.trans_type.lower() == 'expense']

    if len(expenses) <2:
        return 0.0, 'insufficient data for AI prediction(need at least 2 expenses).'

    recent_expenses = expenses [-3:]
    predicted_amount = sum(recent_expenses)/ len (recent_expenses)

    advice = 'spring trend is stable.'
    if predicted_amount > (sum(expenses) / len(expenses)) * 1.15:
        advice = 'warning: recent spending is trending 15% higher than your overall average!'

    return predicted_amount, advice    
        
