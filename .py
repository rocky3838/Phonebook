import sys

def initial_phone_book():
    rows,cols = int(input("Enter number of contacts. ")),5
    phone_book = []
    print(phone_book)
    for i in range(rows):
        print("Enter contact %d details: " % (i+1))
        temp = []
        for j in range(cols):
            if j == 0:
                temp.append(input("  Name: "))
            elif j == 1:
                temp.append(input("  Phone Number: "))
            elif j == 2:
                temp.append(input("  Email: "))
            elif j == 3:
                temp.append(input("  Date of birth: "))
            elif j == 4:
                temp.append(input(" category-collegue/freind/relative: "))

        phone_book.append(temp)
    print( phone_book)
    return phone_book

def menu():
    print("\nPhone Book Menu:")
    print("1. Add Contact")
    print("2. Remove Contacts")
    print("3. Clear all Contacts")
    print("4.Search contacts")
    print("5. Display all contacts")
    print("6. Exit from phonebook")

    choice=int(input("Enter your choice: "))
    return choice

