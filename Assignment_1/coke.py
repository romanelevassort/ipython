y=50 # y is an integer
coin= [5,10,25] #list of accepted coin

print("Amount Due: 50")

while y> 0:
    x=int(input("Insert Coin:"))        #x is an integer
    if x not in coin:                   #verify if the coin insered is accepted
         print("Amount Due:",y)         #print how much the person need to insert coin
    else:
        y=y-x
        if y>0:                         #verify if the amount of coin insert is enough or not
            print("Amount Due:",y)      #print how much the person need to pay
        elif y==0:
            print("Change Owed: 0")     #the person introduced the right amout of coins
        else:
            print("Change Owed:",-y)    #print how much the machine will give the person coins back



