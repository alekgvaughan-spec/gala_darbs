from storage import load_expenses, save_expenses
from logic import sum_total
from datetime import date, datetime
import sys
import os
import json





"""
start choice- function shows options from which to choose

args
None

returns
printed message with choice

"""
def start_choice():
    print("1)Pievienot izdevumu")
    print("2)Parādīt izdevumus")
    print("7)Iziet")
    ievade=input()
    if ievade=="7":
        print("exit")
        sys.exit
    if ievade=="1":
        print("Datums (YYYY-MM-DD):")
        check=False
        while check==False:
            datums=input()
            check=is_valid_date(datums)
        print(f"Datums - {datums}")
        item_num=1
        for item in CATEGORIES:
            print(f"{item_num}) {item}")
            item_num+=1
        print("Izvēlies(1-7)")
        kategorija=CATEGORIES[int(input())-1]
        check=False
        #Jāpārbauda vai ievadīts ir skaitlis
        while check==False:
            print("Summa (EUR):")
            summa=input()
            check=check_numb(summa)
        print("Apraksts:")
        apraksts=input()
        add(datums, kategorija, summa, apraksts)
    if ievade=="2":
        izdevumu_saraksts = load_expenses()
        print("Datums /  Kategorija / summa / apraksts")
        list()
        print(f"Kopējā izmaksu summa ir {sum_total(izdevumu_saraksts)} EUR")
        


#saraksts ar kategorijām
CATEGORIES = [
    "Ēdiens",
    "Transports",
    "Izklaide",
    "Komunālie maksājumi",
    "Veselība",
    "Iepirkšanās",
    "Cits"
]



"""Add new expenses list entry
    args
    Datums, Kategorija, summa, apraksts- information we need to add to list

    returns
    added entries in JSON file
 """

def add(datums,kategorija,summa,apraksts):
   # print("ADD FUNCTION RUNNING")
    izdevumu_saraksts = load_expenses()
    izdevumu_saraksts.append({"datums": datums,"kategorija": kategorija,"summa":summa,"apraksts":apraksts})
    save_expenses(izdevumu_saraksts)
    print(f"Pievienots: {datums} / {kategorija} / {summa} EUR / {apraksts}")
    return True

"""
list function- prints list of all entries

args
None

returns
list of all entries
"""

def list():
    izdevumu_saraksts = load_expenses() 
    print("Izdevumu saraksts:")
    for item in izdevumu_saraksts:
        print(f"{item['datums']} / {item['kategorija']} / {item['summa']} / {item['apraksts']}")
    return True
"""
clear function- clears all entries in storage file

args
none

returns
empty list
"""
def clear():
    save_expenses([])
    print("expenses list cleared.")
"""
Check_numb- check if inserted is a positive number

args
value

returns
True- positive number
False- not positive number
"""
def check_numb(skaitlis):
    try:
        skaitlis = float(skaitlis)
    except ValueError:
        print("Expense must be number")
        return False

    if skaitlis < 0:
        print("Expense cannot be negative")
        return False

    return True
""""
is_valid_date- function checks if the date is in correct form

args
Inserted value

returns
True- date format is correct
False- date format is not correct
"""
def is_valid_date(text):
    #Pārbauda, vai teksts ir derīgs datums YYYY-MM-DD formātā
    try:
        datetime.strptime(text, "%Y-%m-%d")
        return True
    except ValueError:
        print("Date format is not correct. Try again!")
        return False


if __name__ == "__main__":
    start_choice()