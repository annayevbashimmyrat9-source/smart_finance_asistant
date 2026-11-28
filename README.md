# Smart Finance & AI Expense Assistant

A modular, object-oriented personal finance management and expense prediction CLI application built with pure Python.

## Features
- **Modular Architecture**: Separated into data models (`models.py`), persistent storage (`data_manager.py`), analytics engine (`analytics_engine.py`), and main controller (`main.py`).
- **Persistent JSON Storage**: Automatically saves and loads all income and expense records without external database dependencies.
- **Category-Based Analytics**: Calculates total income, total expenses, net balance, and spending breakdowns by category.
- **AI Expense Prediction**: Uses a moving average algorithm to predict upcoming expenses and alerts the user if recent spending exceeds their historical average by 15%.

## How to Run
1. Clone the repository or download the project folder.
2. Run the main application:
   ```bash
   python main.py
   ```
   
