from storage import load_expenses, save_expenses
from logic import sum_total, filter_by_month, get_year_months, get_date, sum_by_category
from datetime import date, datetime
from export import export_to_csv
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
    print("3)Filtrēt")
    print("4)Kopsavilkums pa kategorijām")
    print("5)Dzēst ierakstu")
    print("6)CSV exports")
    print("7)Iziet")
    ievade=input()
    if ievade=="7":
        print("exit")
        sys.exit
    #daļa lai pievienotu papildus ierakstu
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
    #izmaksu saraksta daļa
    if ievade=="2":
        izdevumu_saraksts = load_expenses()
        print("Datums /  Kategorija / summa / apraksts")
        print("-----------------------------------------")
        list()
        print("-----------------------------------------")
        print(f"Kopējā izmaksu summa ir {sum_total(izdevumu_saraksts)} EUR")
    #filter daļa
    if ievade=="3":
        izdevumu_saraksts = load_expenses()
        months=get_year_months(izdevumu_saraksts)
        i = 1
        for month in months:
            print(f"{i}) {month}")
            i = i + 1
        print("Izvēlies mēnesi:")
        choice = int(input()) - 1
        selected_month = months[choice]
        izdevumu_saraksts.sort(key=get_date)
        filtered = filter_by_month(izdevumu_saraksts, selected_month)
        print("Datums /  Kategorija / summa / apraksts")
        print("------------------------------------")
        sum_month=0
        count=0
        for item in filtered:
             print(f"{item['datums']} / {item['kategorija']} / {item['summa']} / {item['apraksts']}")
             sum_month+=float(item['summa'])
             count+=1
        print("-------------------------------------")
        print(f"Kopā: {sum_month} EUR ({count} ieraksti/s)")
    #sum by category daļa
    if ievade=="4":
        item_num=1
        print("Expenses by category:")
        izdevumu_saraksts = load_expenses()
        for item in CATEGORIES:
            if sum_by_category(izdevumu_saraksts,item)>0:
                print(f"{item_num}) {item}- {sum_by_category(izdevumu_saraksts,item)} EUR")
                item_num+=1
    #dzēšanas daļa
    if ievade=="5":
        izdevumu_saraksts = load_expenses()
        i = 1
        print("Numurs / datums / kategorija / summa / apraksts")
        for item in izdevumu_saraksts:
            print(f"{i}) {item['datums']} / {item['kategorija']} / {item['summa']} / {item['apraksts']}")
            i += 1
        print("Kuru dzēst? (numurs vai 0, lai atceltu)")
        dzest=int(input())
        if dzest==0:
            print("exit")
            sys.exit
        elif dzest<0 or dzest>i:
            print("Izdevuma ar šādu numuru nav")
            sys.exit
        else:
            item=izdevumu_saraksts[dzest-1]
            print(f"Dzēsts: {dzest}) {item['datums']} / {item['kategorija']} / {item['summa']} / {item['apraksts']}")
            del izdevumu_saraksts[dzest-1]
            save_expenses(izdevumu_saraksts, 'expenses.json')
    #CSV eksports
    if ievade=="6":
        izdevumu_saraksts = load_expenses()
        print("Faila nosaukums")
        filename=input()
        export_to_csv(izdevumu_saraksts,filename)
        print("CSV fails izveidots")

        
       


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