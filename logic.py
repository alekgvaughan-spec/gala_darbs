from storage import load_expenses

"""
total- function summs total of all expenses in the list

args
json file list with expenses

returns
total sum
"""

def sum_total(izdevumu_saraksts):
    total_price=0
    for item in izdevumu_saraksts:
        total_price=total_price+float(item['summa'])       
    return total_price
"""
filter_by_month
-function will give sorted set of all different year with month combinations

args
inserted list of expenses

returns
sorted list of months
"""
def get_year_months(expenses):
    months = set()

    for item in expenses:
        date = item["datums"]
        year_month = date[:7]   # "2026-03"
        months.add(year_month)

    return sorted(months)
"""
filter by month- function will filter entries with chousen year and month

args
expenses- expense list(from JSON file)
year_month- chousen Year and month which to filter

returns
result- list with entries from expense list

"""
def filter_by_month(expenses, year_month):
    result = []

    for item in expenses:
        if item["datums"].startswith(year_month):
            result.append(item)

    return result
"""
get_date - function takes "datums" part of entry

args
entry

returns
gives back "datums"part
"""
def get_date(item):
    return item["datums"]