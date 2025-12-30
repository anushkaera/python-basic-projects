#expense tracker

expenses = [] #list of all expenses in form of dictionaries
print ("Welcome to expense tracker")

while True:
    print("===Menu===")
    print("1. ADD EXPENSE ")
    print("2. View all expenses")
    print("3. View total expenditure")
    print("4. Exit")

    choice= int(input("please enter your choice:   "))

#1. add expense
    if (choice ==1):
        date= input("enter the date on which you have spent: ")
        category= input("enter the category(food, travel, makeup):  ")
        description= input("enter details: ")
        amount= float(input("enter the amount: "))

        expense ={
            "date": date,
            "category": category,
            "description": description,
            "amount": amount,
        }

        expenses.append(expense)
        print("  \n escpenses added successfully.")

# 2. view all expenses
    elif(choice ==2):
        if(len(expenses)==0):
            print("No Expenses added.")
        else:
            print("===here is the expense===")
       #list traversal with for loop
        count=1
        for EachExpenditure in expenses:   #we know its in the form of dictionary
            print(f"expenditure1 {count} -> {EachExpenditure[date]}, {EachExpenditure[category] }, {EachExpenditure[description]},{EachExpenditure[amount]}")  

        #(f)=use of formatted string(double quoteske andar variable ka value chahiye tb)
        #variables in curly brackets
            count=count+1

# 3. total expenditure
    elif(choice==3):
        total=0
        for EachExpenditure in expenses:
            total = total + EachExpenditure["amount"]
        print(" \n total expenditure= ", total ) 

# 4. exit
    elif(choice==4):
        print("Thankyou")
        break
    else:
        print("invalid choice, try again")
        

