def growth_schedule(principal,rate,years):
    balance=principal
    for year in range(1,years+1):
        interest=balance*rate
        balance=balance+interest
        print(f"Year{year}: ${balance:.2f} (earned${interest:.2f})")
    return balance

principal=float(input("Enter starting amount: $"))
rate=float(input("Enter annual interest rate(e.g. 0.08 for 8%)"))
years=int(input("Enter number of years:"))

final_balance=growth_schedule(principal,rate,years)
print(f"\nFinal balance: ${final_balance:.2f}")
