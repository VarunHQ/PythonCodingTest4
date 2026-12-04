class Book:
    def __init__(self, title, author, is_borrowed):
        self.title = title
        self.author = author
        self.is_borrowed = is_borrowed

    def borrow(self):
        if self.is_borrowed == True:
            print("This book is borrowed. Try again later.")
        else:
            self.is_borrowed = True
            print("Thank you for borrowing this book!")
    def return_book(self):
        if self.is_borrowed == False:
            print("This book is not borrowed yet. If you want you can borrow it!")
        else:
            self.is_borrowed = False
            print("Thank you for returning this book!")

Book1 = Book("Robotics Simplified", "Dr. Jisu Elsa Jacob & Manjunath Ne", False)
Book2 = Book("Make Your First Robot", "Vineesh Kumar K K", False)
Book3 = Book("Robot Builder", "John Baichtal", False)

want_book = input("Which book you want to borrow? (Robotics Simplified/Book1), (Make Your First Robot/Book2), (Robot Builder/Book3): ")


if want_book == "Robotics Simplified" or want_book == "Book1":
    Book1.borrow()
    print("You have borrowed Robotics Simplified by Dr. Jisu Elsa Jacob & Manjunath Ne.")
    is_borrowed = Book1.is_borrowed
elif want_book == "Make Your First Robot" or want_book == "Book2":
    Book2.borrow()
    print("You have borrowed Make Your First Robot by Vineesh Kumar K K.")
    is_borrowed = Book2.is_borrowed
else:
    Book3.borrow()
    print("You have borrowed Robot Builder by John Baichtal.")
    is_borrowed = Book3.is_borrowed

another_book = input("Do you want another book? (yes/no): ")
if another_book == "yes":
    want_book = input("Which book you want to borrow? (Robotics Simplified/Book1), (Make Your First Robot/Book2), (Robot Builder/Book3): ")

    if want_book == "Robotics Simplified" or want_book == "Book1":
        Book1.borrow()
        if is_borrowed == True:
            print("This book is borrowed. Try again later.")
        else:
            print("You have borrowed Robotics Simplified by Dr. Jisu Elsa Jacob & Manjunath Ne.")
        is_borrowed = Book1.is_borrowed
    elif want_book == "Make Your First Robot" or want_book == "Book2":
        Book2.borrow()
        if is_borrowed == True:
            print("This book is borrowed. Try again later.")
        else:
            print("You have borrowed Make Your First Robot by Vineesh Kumar K K.")
        is_borrowed = Book2.is_borrowed
    else:
        Book3.borrow()
        if is_borrowed == True:
            print("This book is borrowed. Try again later.")
        else:
            print("You have borrowed Robot Builder by John Baichtal.")
        is_borrowed = Book3.is_borrowed
else:
    print("Thank you for using our library services. Have a great day!")

want_return = input("Do you want to return a book? (yes/no): ")
if want_return == "yes":
    return_book = input("Which book you want to return? (Robotics Simplified/Book1), (Make Your First Robot/Book2), (Robot Builder/Book3): ")

    if return_book == "Robotics Simplified" or return_book == "Book1":
        Book1.return_book()
    elif return_book == "Make Your First Robot" or return_book == "Book2":
        Book2.return_book()
    else:
        Book3.return_book()
print("")
print(" ===== Borrowed Books ===== ")
print(f"Book 1: {Book1.title}, Borrowed: {Book1.is_borrowed}")
print(f"Book 2: {Book2.title}, Borrowed: {Book2.is_borrowed}")
print(f"Book 3: {Book3.title}, Borrowed: {Book3.is_borrowed}")
print("Thank you for using this program!")
print("====================================")