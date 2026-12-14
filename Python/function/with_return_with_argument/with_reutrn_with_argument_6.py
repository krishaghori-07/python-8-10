#bank account management system
def bank_account(name,balance,deposit,withdraw):
    print("\n======================Bank Account=============================")

    print("Account Holder:",name)
    print("Opening Balance:",balance)
    print("Deposit Amount:",deposit)
    print("Withdrawal Amount:",withdraw)
    balance=balance+deposit
    if withdraw<=balance:
        balance=balance-withdraw
        print("\n withdrawal successful.")
    else:
        print("\n Insufficient balance!")

    print("---------------------------------------------------------")
    print("Available Balance:",balance)
    return balance

print("=========welcome to ABC bank======================")
name=input("enter account holder name:")
opening_balance=float(input("enter opening_balance:"))
desposite_amount=float(input("enter desposit amount:"))
withdraw_amount=float(input("enter withdrawal amount:"))

final_balance=bank_account(
    name,
    opening_balance,
    desposite_amount,
    withdraw_amount
)

print("\n===========Account Summary==============")
print("Acccount holder:",name)
print("Final Acoount balance:",final_balance)

if final_balance>=10000:
    print("Account Status:Premium")

elif final_balance>=1000:
    print("Account Status:active")

else:
    print("Account Status:Low Balance")

print("\n Thank You For Banking With Us")

