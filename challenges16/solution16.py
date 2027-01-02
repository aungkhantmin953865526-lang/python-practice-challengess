products = {
    "Laptop": 5,
    "Mouse": 20,
    "Keyboard": 8,
    "Monitor": 3,
    "USB": 0,
    "Headphone": 12
}
highest_stock = 0
highest_stock_item = ""
lowest_stock = products["Laptop"]
lowest_stock_item = "Laptop"
out_of_stock=[]
low_stock = {}
number_of_stock= 0
total_stock=0
for name, stock in products.items():
    print(f"{name}: {stock}")
    if stock > highest_stock:
        highest_stock = stock
        highest_stock_item = name
    total_stock += stock
    if stock ==0:
       out_of_stock.append(name)
    if stock <= 5 :
        low_stock[name] = stock
    if stock > 0:
        number_of_stock += 1
    if stock < lowest_stock:
        lowest_stock = stock
        lowest_stock_item = name
def check_stock(product_name):
    if product_name in products:
        print(products[product_name])
    else:
        print("Product not found")
check_stock("Laptop")
print(f"Highest stock: {highest_stock} ({highest_stock_item})")
print(f"Lowest stock: {lowest_stock} ({lowest_stock_item})")
print(f"Out of stock items:{out_of_stock}")
print(f"Low stock items: {low_stock}")
print(f"Number of items with stock: {number_of_stock}")
print(f"Total stock: {total_stock}")
print(f"Average stock: {total_stock/len(products)}")