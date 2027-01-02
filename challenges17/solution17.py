accounts = {
    "Aung": 50000,
    "Mg Mg": 30000,
    "Su Su": 75000,
    "Kyaw": 20000,
    "Mya Mya": 60000
}
total = 0
highest_balance = 0
highest_balance_holder = ""
lowest_balance = accounts["Aung"]
lowest_balance_holder = "Aung"
rich_accounts = {}
low_accounts = []
count = 0
for name, balance in accounts.items():
    print(f"{name}: {balance}")
    if balance :
        total += balance
    if balance > highest_balance:
        highest_balance = balance
        highest_balance_holder = name
    if balance < lowest_balance:
        lowest_balance = balance
        lowest_balance_holder = name
    if balance > 30000:
        rich_accounts[name] = balance
    if balance < 30000:
        low_accounts.append((name, balance))
    if balance > 50000:
        count += 1
    
print(f"Total balance: {total}")
print(f"Highest balance: {highest_balance}",",",f"Holder: {highest_balance_holder}")
print(f"Lowest balance: {lowest_balance}",",",f"Holder: {lowest_balance_holder}")
print("Rich accounts:", rich_accounts)
print("Low accounts:", low_accounts)
print("Number of accounts with balance greater than 50000:", count)