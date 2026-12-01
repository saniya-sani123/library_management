from db import connect
from datetime import date

def issue_book():
    con = connect()
    cur = con.cursor()

    book_id = int(input("Enter book ID: "))
    member_id = int(input("Enter member ID: "))

    cur.execute("SELECT quantity FROM books WHERE book_id=%s", (book_id,))
    book = cur.fetchone()

    cur.execute("SELECT * FROM members WHERE member_id=%s", (member_id,))
    member = cur.fetchone()

    if book and member:
        if book[0] > 0:
            sql = """INSERT INTO issued_books
                     (book_id, member_id, issue_date)
                     VALUES (%s, %s, %s)"""

            cur.execute(sql, (book_id, member_id, date.today()))

            cur.execute(
                "UPDATE books SET quantity=quantity-1 WHERE book_id=%s",
                (book_id,)
            )

            con.commit()
            print("Book issued successfully!")
        else:
            print("Book is not available.")
    else:
        print("Invalid book ID or member ID.")

    con.close()


def return_book():
    con = connect()
    cur = con.cursor()

    issue_id = int(input("Enter issue ID: "))

    cur.execute(
        "SELECT book_id, status FROM issued_books WHERE issue_id=%s",
        (issue_id,)
    )

    record = cur.fetchone()

    if record:
        if record[1] == "Issued":
            book_id = record[0]

            cur.execute(
                """UPDATE issued_books
                   SET return_date=%s, status='Returned'
                   WHERE issue_id=%s""",
                (date.today(), issue_id)
            )

            cur.execute(
                "UPDATE books SET quantity=quantity+1 WHERE book_id=%s",
                (book_id,)
            )

            con.commit()
            print("Book returned successfully!")
        else:
            print("This book has already been returned.")
    else:
        print("Issue ID not found.")

    con.close()


def view_issued_books():
    con = connect()
    cur = con.cursor()

    sql = """SELECT i.issue_id, b.title, m.name,
                     i.issue_date, i.return_date, i.status
              FROM issued_books i
              JOIN books b ON i.book_id=b.book_id
              JOIN members m ON i.member_id=m.member_id"""

    cur.execute(sql)
    rows = cur.fetchall()

    print("\n--- ISSUED BOOK RECORDS ---")

    for row in rows:
        print(row)

    con.close()