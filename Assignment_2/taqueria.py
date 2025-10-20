d={
    "Baja Taco": 4.25,
    "Burrito": 7.50,
    "Bowl": 8.50,
    "Nachos": 11.00,
    "Quesadilla": 8.50,
    "Super Burrito": 8.50,
    "Super Quesadilla": 9.50,
    "Taco": 3.00,
    "Tortilla Salad": 8.00
}
#d is a dict of items on the menu


total=0     #total is a float
while True:
    try:
        item = input("Item: ").title()      #ask the person for the item and put it in titlecase
        if item in d:                       #check if the item is in the menu (d)
            total+=d.get(item,0)            #the total of cost
            print (f"Total : ${total:.2f}") #print the total with 2 decimal
    except EOFError:                        #end the program when the person inputs control-d
        print()
        break


