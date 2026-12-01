from books import add_book, view_books, search_book, update_book, delete_book
from members import add_member, view_members
from issue_return import issue_book, return_book, view_issued_books

while True:
    print("\n===== LIBRARY MANAGEMENT SYSTEM =====")
    print("1. Add Book")
    print("2. View Books")
    print("3. Search Book")
    print("4. Update Book")
    print("5. Delete Book")
    print("6. Add Member")
    print("7. View Members")
    print("8. Issue Book")
    print("9. Return Book")
    print("10. View Issued Books")
    print("11. Exit")

    choice = input("Enter your choice: ")

    if choice == '1':
        add_book()

    elif choice == '2':
        view_books()

    elif choice == '3':
        search_book()

    elif choice == '4':
        update_book()

    elif choice == '5':
        delete_book()

    elif choice == '6':
        add_member()

    elif choice == '7':
        view_members()

    elif choice == '8':
        issue_book()

    elif choice == '9':
        return_book()

    elif choice == '10':
        view_issued_books()

    elif choice == '11':
        print("Thank you for using Library Management System!")
        break

    else:
        print("Invalid choice. Please try again.")