import os
import json

def load_expenses(expenses_fails = 'expenses.json'):
    """Load expense list from the JSON file. If the file does not exist, return an empty list."""
    if not os.path.exists(expenses_fails):
        return []
    with open(expenses_fails, 'r', encoding='utf-8') as fails:
        return json.load(fails)

def save_expenses(saraksts_ar_izdevumiem, expenses_fails = 'expenses.json'):
    """Save the expenses list to the JSON file."""
    with open(expenses_fails, 'w', encoding='utf-8') as kkk:
        json.dump(saraksts_ar_izdevumiem,kkk, ensure_ascii=False, indent=2)