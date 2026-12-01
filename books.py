from db import connect

def add_book():
    con = connect()
    cur = con.cursor()

    title = input("Enter book title: ")
    author = input("Enter author name: ")
    quantity = int(input("Enter quantity: "))

    if quantity < 0:
        print("Quantity cannot be negative.")
        con.close()
        return

    sql = "INSERT INTO books (title, author, quantity) VALUES (%s, %s, %s)"
    cur.execute(sql, (title, author, quantity))

    con.commit()
    print("Book added successfully!")

    con.close()
def view_books():
    con = connect()
    cur = con.cursor()

    cur.execute("SELECT * FROM books")
    rows = cur.fetchall()

    print("\n--- BOOK LIST ---")
    for row in rows:
        print(row)

    con.close()


def search_book():
    con = connect()
    cur = con.cursor()

    title = input("Enter book title to search: ")

    sql = "SELECT * FROM books WHERE title LIKE %s"
    cur.execute(sql, ("%" + title + "%",))

    rows = cur.fetchall()

    if rows:
        for row in rows:
            print(row)
    else:
        print("Book not found.")

    con.close()


def update_book():
    con = connect()
    cur = con.cursor()

    book_id = int(input("Enter book ID to update: "))

    cur.execute("SELECT * FROM books WHERE book_id=%s", (book_id,))
    book = cur.fetchone()

    if book:
        title = input("Enter new title: ")
        author = input("Enter new author: ")
        quantity = int(input("Enter new quantity: "))

        sql = """UPDATE books
                 SET title=%s, author=%s, quantity=%s
                 WHERE book_id=%s"""

        cur.execute(sql, (title, author, quantity, book_id))
        con.commit()

        print("Book updated successfully!")
    else:
        print("Book ID not found.")

    con.close()


def delete_book():
    con = connect()
    cur = con.cursor()

    book_id = int(input("Enter book ID to delete: "))

    cur.execute("SELECT * FROM books WHERE book_id=%s", (book_id,))
    book = cur.fetchone()

    if book:
        try:
            cur.execute("DELETE FROM books WHERE book_id=%s", (book_id,))
            con.commit()
            print("Book deleted successfully!")
        except Exception:
            con.rollback()
            print("Cannot delete this book because it has issue records.")
    else:
        print("Book ID not found.")

    con.close()