books = {
    "Python": 5,
    "Java": 3,
    "C++": 0,
    "HTML": 7,
    "JavaScript": 2,
    "Linux": 4
}
total =0
highest_quantity = 0
highest_quantity_books = ""
lowest_quantity = books["Python"]
lowest_quantity_books = "Python"
unavilable_books = []
lowest_quantity_avilable = {}
for name, quantity in books.items():
    print(f"{name}: {quantity}")
    if quantity:
        total += quantity
    if quantity > highest_quantity:
        highest_quantity = quantity
        highest_quantity_books = name
    if quantity < lowest_quantity:
        lowest_quantity = quantity
        lowest_quantity_books = name
    if quantity == 0:
        unavilable_books.append(name)
    if quantity < 3:
        lowest_quantity_avilable[name] = quantity

def show_books():
    print("Books available in the library:")
    for name, quantity in books.items():
        print(f"{name}: {quantity}")

show_books()

def search_books():
    print("You can search in the library")
    for name, quantity in books.items():
        if quantity > 0:
            print(f"{name}: {quantity}")
        else:
            print(f"{name}: Not available")

search_books()

def add_books(book_name, quantity):
    if book_name in books:
        books[book_name] += quantity
    else:
        books[book_name] = quantity
add_books("C#",5)
add_books("IEE",3)
def borrow_books(book_name):
    if book_name in books and books[book_name] > 0:
        books[book_name] -= 1
        print(f"You have borrowed {book_name}.")
    else:
        print(f"{book_name} is not available for borrowing.")
borrow_books("Python")
print("After borrowing books:", books)
def return_books(book_name):
    if book_name in books:
        books[book_name] += 1
        print(f"You have returned {book_name}.")
return_books("Python")
print("After returning books:", books)
print("After adding books:", books)
print(f"Total books available: {total}")
print(f"highest_quantity_books: {highest_quantity_books}",f"highest-quantity: {highest_quantity}")
print(f"lowest_quantity_books: {lowest_quantity_books}",f"lowest-quantity: {lowest_quantity}")
print(f"unavilable_books: {unavilable_books}")
print(f"lowest_quantity_avilable: {lowest_quantity_avilable}")
