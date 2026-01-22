import csv
import pandas as pd


def cash_flow_record(income: float, expenses: float):
    
    if income < 0:
        raise ValueError("Income cannot be negative")
    
    if expenses < 0:
        raise ValueError("Expenses cannot be negative")
    
    net_cashflow = income - expenses

    if net_cashflow > 0:
        status = "Positive"
    elif net_cashflow == 0:
        status = "Break Even"
    else:
        status = "Negative"

    record = {
        "income": income,
        "expenses": expenses,
        "net_cashflow": net_cashflow,
        "status": status
    }

    return record

def cash_flow_from_csv(file_path: str):
    income = 0
    expenses = 0
    with open(file_path, newline="") as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            amount = float(row["amount"])
            if amount > 0:
                income += amount
            else:
                expenses += abs(amount)
            
    return cash_flow_record(income, expenses)

def cash_flow_from_excel(file_path: str):
    df = pd.read_excel(file_path)
    income = 0
    expenses = 0
    for amount in df("amount"):
        if amount > 0:
            income += amount
        else:
            expenses += abs(amount)
    
    return cash_flow_record(income, expenses)


