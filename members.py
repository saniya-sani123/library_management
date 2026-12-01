from db import connect

def add_member():
    con = connect()
    cur = con.cursor()

    name = input("Enter member name: ")
    phone = input("Enter phone number: ")

    sql = "INSERT INTO members (name, phone) VALUES (%s, %s)"
    cur.execute(sql, (name, phone))

    con.commit()
    print("Member registered successfully!")

    con.close()


def view_members():
    con = connect()
    cur = con.cursor()

    cur.execute("SELECT * FROM members")
    rows = cur.fetchall()

    print("\n--- MEMBER LIST ---")
    for row in rows:
        print(row)

    con.close()