from models import Transaction
from data_manager import save_transactions, load_transaction
from analytics_engine import calculate_summary, predict_next_expense

def main ():
    transactions = load_transaction()
    print ('=== Smart Finance & AI Expense Assistant ===')
    print (f'Loaded {len(transactions)} previos records.')

    while True:
        print ('n---MENU---')
        print ('1. Add Income')
        print ('2. Add Expense')
        print ('3. View All  Transactions')
        print ('4. Financial Summary & AI Prediction')
        print ('5. Save & Exit')

        choise = input('Select an option (1-5):')

        if choise in ['1','2']:
            trans_type = 'income' if choise == '1' else 'expense'
            category = input ('Category (e.g., Salary, Market, Rent):').strip()
            description = input ("short description: ").strip()
            date = input ('Date(YYYY-MM-DD):').strip()

            try:
                amount = float(input ('Amount ($):').strip())
                new_trans =Transaction(trans_type, category, amount, description,date)
                transactions.append (new_trans)
                save_transactions(transactions)
                print ('Transaction saved successfully!')
            except ValueError:
                print ('Error: Please entera valid number for the amount!')

        elif choise == '3':
            print ('\n--- Transaction History---')
            if not transactions :
                print ('No transactions found yet.')
            for item in transactions :
                print (item.get_summary())

        elif choise == '4' :
            inc, exp, bal, cats = calculate_summary(transactions)
            pred, advice = predict_next_expense(transactions)

            print ('\n--- Financial Report---')
            print (f'Total Income:+${inc:.2f}')
            print (f'Total Expense: -${exp:.2f}')
            print (f'Net Balance: ${bal:.2f}')

            print ('\n--- AI  Expense Prediction---')
            if pred > 0:
                print (f'Predicted Next Expense: ${pred:.2f}')
            print (f'AI Insight: {advice}')

        elif choise == '5':
            save_transactions(transactions)
            print(f'All data saved. Goodbye!')
            break

        else:
            print ('Invalid choise! Please enter a number between 1 and 5.')

if __name__ == '__main__':
    main()
