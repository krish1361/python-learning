import calendar
import json
from datetime import date
try:
    with open("transactions.json", "r") as file:
        Transactions = json.load(file)
except FileNotFoundError:
    Transactions = []
except json.JSONDecodeError:
    Transactions = []

Total_Income = 0
Total_Expense = 0
Balance = 0
while True:
 print("====== PERSONAL EXPENSE TRACKER =====")
 print("1. Add Income")
 print("2. Add Expense")
 print("3. View Transactions")
 print("4. Check Balance")
 print("5. Expense Summary")
 print("6. Exit")
 try : 
  Choice = int(input("Enter your choice:"))
 except ValueError:
   print("Please enter numbers in between 1 to 6 only\n Thankyou!")
   continue
 if Choice == 6:
  break
 elif Choice<1 or  Choice>6 :
  print("Invalid choice...!")
  continue
  
 if Choice == 1:
   Source = input("Enter your income Source:").strip()
   if not Source.strip():
     print("Please enter your income Source...!!!\nThankyou...!!!")
     continue
   try:
     Amount = float(input("Enter your income amount:"))
   except ValueError:
     print("Please enter your Salary in number only...!!!\n Thankyou!!!")
     continue
   if Amount<=0 :
     print("Invalid amount...! \n Please Enter an valid value ")
   else :
    Date = date.today()
    Transactions.append({"type":"Income","Source":Source,"Amount":Amount,"Date":str(Date)})
    with open("transactions.json", "w") as file:
      json.dump(Transactions, file)
      print("Income added successfully!")
 elif Choice == 2:
  expense = input("Enter your expense category:").strip()
  if not expense.strip():
    print("Please enter an valid category...!!!\nThankyou...!!!")
    continue
  try:
   exp_amount= float(input("Enter expense amount:"))
  except ValueError:
    print("Please enter your expense amount...!!!\nThankyou...!!!")
    continue
  if exp_amount<=0 :
       print("Invalid amount...! \n Please Enter an valid value ")
  else :
    Date = date.today()
    Transactions.append({"type": "Expense", "Expense": expense, "Amount": exp_amount,"Date":str(Date)})
    with open("transactions.json", "w") as file:
     json.dump(Transactions, file)
     print("Expense added successfully!")
 elif Choice ==3:
  for Transaction in Transactions:
   print(Transaction)
 elif Choice == 4:
  Total_Income = 0
  Total_Expense = 0
  for transaction in Transactions:
   if transaction["type"] == "Income" :
    Total_Income = Total_Income +transaction["Amount"]
   elif transaction["type"] == "Expense" :
    Total_Expense = Total_Expense +transaction["Amount"]
  
  Balance= Total_Income - Total_Expense
  if Balance<0:
     print("Warning\nyou are spending more than your income..!!")
  print("Total Income:",Total_Income)
  print("Total Expense:",Total_Expense)
  print("Balance:",Balance)
 elif Choice == 5:
  for number,month in enumerate(calendar.month_name[1:],start=1):
    print(number,month)
  try:
    Month = int(input("Select month number:"))
  except ValueError:
    print("Please select the number in between 1 to 12 only...!!!\nThankyou...!!!")  
    continue
  if Month < 1 or Month > 12:
    print("Please Enter select a number between 1 and 12...!!!")
    continue
  Expense = {}
  for transaction in Transactions: 
    if transaction.get("Date") and int(transaction["Date"][5:7]) == Month:  
     if transaction["type"]  == "Expense":
      category = transaction["Expense"].capitalize()
      amount = transaction["Amount"]
      if category in Expense:
       Expense[category] += amount
      else:
         Expense[category] = amount 
  print(Expense)