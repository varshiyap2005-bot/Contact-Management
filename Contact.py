import sqlite3


conn = sqlite3.connect("contact.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS contact (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    phone TEXT NOT NULL
)
""")
conn.commit()

while True:
    print("\n1. Add Contact")
    print("2. View All Contacts")
    print("3. Search Contact by Name")
    print("4. Update Contact")
    print("5. Delete Contact")
    print("6. Exit")

    ch = input("Enter choice: ")

    if ch == '1':
        cid = input("Enter Contact ID: ")
        name = input("Enter Name: ")
        phone = input("Enter Phone Number: ")

        try:
            cursor.execute("INSERT INTO contact (id, name, phone) VALUES (?, ?, ?)", (cid, name, phone))
            conn.commit()
            print("Contact added successfully.")
        except Exception as e:
            print("Error:", e)

    elif ch == '2':
        cursor.execute("SELECT * FROM contact")
        rows = cursor.fetchall()
        for row in rows:
            print(f"ID: {row[0]}, Name: {row[1]}, Phone: {row[2]}")

    elif ch == '3':
        name = input("Enter name to search: ")
        cursor.execute("SELECT * FROM contact WHERE name LIKE ?", ('%' + name + '%',))
        rows = cursor.fetchall()
        for row in rows:
            print(f"ID: {row[0]}, Name: {row[1]}, Phone: {row[2]}")
        if not rows:
            print("No contact found.")

    elif ch == '4':
        cid = input("Enter ID to update: ")
        new_name = input("Enter new name: ")
        new_phone = input("Enter new phone number: ")
        cursor.execute("UPDATE contact SET name = ?, phone = ? WHERE id = ?", (new_name, new_phone, cid))
        conn.commit()
        print("Contact updated.")

    elif ch == '5':
        cid = input("Enter ID to delete: ")
        cursor.execute("DELETE FROM contacts WHERE id = ?", (cid,))
        conn.commit()
        print("Contact deleted.")

    elif ch == '6':
        print("Exiting...")
        break

    else:
        print("Invalid choice.")

conn.close()
