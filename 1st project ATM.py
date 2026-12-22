balance = 10000
action = input("what do you wish to do? deposite withdraw check_balance or exit?:")
while action != "exit":
    while action not in ("deposite", "withdraw", "exit", "check_balance"):
        print("invalid action please enter a valid action")
        action = input("what do you wish to do next?")
    if action == "deposite":
        dep_amount = float(input("how much do you wish to deposite?:"))
        balance = balance + dep_amount
        print(balance)
        action = input("what do you wish to do now?:")
    elif action == "withdraw":
        withdraw_amount= float(input("how much do you wish to withdraw?:"))
        while withdraw_amount > balance:
         print ("invalid try again")
         withdraw_amount = float(input("how much do you wish to withdraw?:"))
        balance = balance - withdraw_amount
        print(balance)
        action = input("what do you wish to do next?:")
    else:
        print(balance)
        action = input("what do you wish to do next?:")
print("Thanks for using our atm! have a nice day!")