import sys
import os
import json

def load_shoplist(iepirkumu_fails = 'iepirkumi.json'):
    """Load shopping list from the JSON file. If the file does not exist, return an empty list."""
    if not os.path.exists(iepirkumu_fails):
        return []
    with open(iepirkumu_fails, 'r', encoding='utf-8') as fails:
        return json.load(fails)

def save_iepirkumi(saraksts_ar_iepirkumiem, iepirkumu_fails = 'iepirkumi.json'):
    """Save the shoppings list to the JSON file."""
    with open(iepirkumu_fails, 'w', encoding='utf-8') as kkk:
        json.dump(saraksts_ar_iepirkumiem,kkk, ensure_ascii=False, indent=2)


def load_prices(cenu_fails = 'prices.json'):
    """Load shopping list from the JSON file. If the file does not exist, return an empty list."""
    if not os.path.exists(cenu_fails):
        return []
    with open(cenu_fails, 'r', encoding='utf-8') as fails:
        return json.load(fails)

def save_prices(saraksts_ar_cenam, cenu_fails = 'prices.json'):
    """Save the price list to the JSON file."""
    with open(cenu_fails, 'w', encoding='utf-8') as kkk:
        json.dump(saraksts_ar_cenam,kkk, ensure_ascii=False, indent=2)




"""Add new shoping list entry
    args
    product, qts, price- information we need to add to list

    returns
    added entries in JSON file
 """
def add(product,qts,price):
   # print("ADD FUNCTION RUNNING")
    product_sum=0
    iepirkumu_saraksts = load_shoplist()
    iepirkumu_saraksts.append({"product": product,"qts": qts, "price": price})
    save_iepirkumi(iepirkumu_saraksts)
    print(f"Pievienots: {product} X {qts} ({price} EUR/gab.) = {float(qts)*float(price)} EUR")
    return True

"""
list function- prints list of all entries

args
None

returns
list of all entries
"""

def list():
    iepirkumu_saraksts = load_shoplist() 
    print("Iepirkumu saraksts:")
    num=1
    for item in iepirkumu_saraksts:
        print(f"{num}. {item['product']} x {item['qts']} - {item['price']} EUR/gab. - {float(item['qts'])*float(item['price'])} EUR")
        num+=1
    return True

"""
total- function summs total of products in the list

args
json fail list with prices

returns
printed sum and count of products
"""

def total():
    iepirkumu_saraksts = load_shoplist() 
    print("Kopā:")
    num=0
    qts_total=0
    total_price=0
    for item in iepirkumu_saraksts:
        total_price=total_price+float(item['price'])*float(item['qts'])
        num+=1
        qts_total+=int(item['qts'])
       
    print(f"Kopā: {round(total_price,2)} EUR ({qts_total} vienības, {num} produkti)")
    num+=1
    return True

"""
clear function- clears all entries in storage file

args
none

returns
empty list
"""
def clear():
    save_iepirkumi([])
    print("Shopping list cleared.")


""""
search- searches through the inputs

args
search name

returns
found contacts with that part of name
"""

"""
def search(name):
    kont_saraksts = load_contacts()
    query = name.lower()
    found_any = False
    skaits=0

    for contact in kont_saraksts:
        if query in contact.get("name", "").lower():
            skaits+=1
            if found_any==False :
                print("Atrasti kontakti:")
            print(f"{skaits}. {contact.get('name')} - {contact.get('phone')}")
            found_any = True

    if not found_any:
        print(f"Nothing found for '{name}'")
"""
""""
Validation- validates if entered values are acceptable quantity and prices are positive

args
sys.argv values

returns
print problem message and exit
"""
def validate():
    try:
        quantity = float(sys.argv[3])
        price = float(sys.argv[4])
    except ValueError:
        print("Quantity and price must be numbers")
        sys.exit()

    if quantity < 0 or price < 0:
        print("Quantity and/or price cannot be negative")
        sys.exit()

    return quantity, price



if __name__ == "__main__":

    if len(sys.argv) < 2: 
        print("Not enterred enough arguments")
        sys.exit()
    

    command = sys.argv[1]
    if command == "add":
        if len(sys.argv) < 5: 
            print("Not enterred enough arguments for add function")
            sys.exit()
        validate()
        product = sys.argv[2]
        qts = (sys.argv[3])
        price = (sys.argv[4])
        add(product,qts, price)

    elif command == "list":
        list()

    elif command == "total":
        total()

    elif command == "clear":
        clear()

    elif command == "search":
        name = sys.argv[2]
        search(name)

