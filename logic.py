from storage import load_expenses

"""
total- function summs total of all expenses in the list

args
json file list with expenses

returns
total sum
"""

def sum_total():
    izdevumu_saraksts = load_expenses()
    print("Kopā:")
    total_price=0
    for item in izdevumu_saraksts:
        total_price=total_price+float(item['summa'])       
    return total_price