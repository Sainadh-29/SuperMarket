# Supermarket Project
from datetime import datetime

name = input("Enter your name: ")

list_of_items = '''
======== AVAILABLE ITEMS ========

**KITCHEN ITEMS**
rice        Rs 20/kg
oil         Rs 100/litre
sugar       Rs 50/kg
salt        Rs 17/kg
drink       Rs 100/litre
paneer      Rs 110/kg
maggiee     Rs 50/kg
boost       Rs 110/kg
curd        Rs 30/litre

**VEGETABLES**
tamota      Rs 20/kg
potato      Rs 32/kg
onions      Rs 25/kg
brinjal     Rs 27/kg
carrot      Rs 40/kg
beans       Rs 110/kg

**FRUITS**
apples      Rs 120/kg
banana      Rs 40/dozen
goava       Rs 60/kg
orange      Rs 55/kg
watermelon  Rs 20/kg
grapes      Rs 90/kg
'''

# item price dictionary
items = {
    "rice": 20,
    "oil": 100,
    "sugar": 50,
    "salt": 17,
    "drink": 100,
    "paneer": 110,
    "maggiee": 50,
    "boost": 110,
    "curd": 30,
    "tamota": 20,
    "potato": 32,
    "onions": 25,
    "brinjal": 27,
    "carrot": 40,
    "beans": 110,
    "apples": 120,
    "banana": 40,
    "goava": 60,
    "orange": 55,
    "watermelon": 20,
    "grapes": 90
}

print("Press 1 to see available items")
option = int(input("Choose option: "))

if option == 1:
    print(list_of_items)

# lists to store bill details
bill_items = []
bill_qty = []
bill_price = []

# item selection loop
while True:
    choose = int(input("Press 1 to buy, 2 to exit: "))
    if choose == 2:
        break
    
    if choose == 1:
        item = input("Enter item name: ").lower()
        qty = int(input("Enter quantity: "))
        
        if item in items:
            price = items[item] * qty
            bill_items.append(item)
            bill_qty.append(qty)
            bill_price.append(price)
            print(f"{item} added to cart.")
        else:
            print("Item not available bava!")
    else:
        print("*you entered a worrng number*")
# calculation
total = sum(bill_price)
gst = total * 0.05
final_amount = total + gst

# billing
if final_amount > 0:
    print("\n" + "="*30, "Sai Supermarket", "="*30)
    print("="*34, "Amalapuram", "="*34)
    print("Name:", name, " " * 20, "Date:", datetime.now())
    print("-"*80)
    print("S.No   Item          Qty      Price")
    
    for i in range(len(bill_items)):
        print(f"{i+1:<6} {bill_items[i]:<12} {bill_qty[i]:<8} Rs {bill_price[i]}")
    
    print("-"*80)
    print("Total Amount:         Rs", total)
    print("GST (5%):             Rs", gst)
    print("-"*80)
    print("Final Amount:         Rs", final_amount)
    print("="*80)
    print("                              ** Thank You! Visit Again! **")
    print("="*80)
