import sqlite3
from datetime import datetime
connection = sqlite3.connect("car_log.db")
cursor = connection.cursor()

cursor.execute('''
    CREATE TABLE IF NOT EXISTS history(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        record_date TEXT,
        mileage INTEGER,
        category TEXT,
        notes TEXT
    )
''')
connection.commit()

print("Database and table successfully created")

def add_record(mileage, category, notes):
    current_date = datetime.now().strftime("%Y-%m-%d %H-%M")
    cursor.execute('''
        INSERT INTO history (record_date, mileage, category, notes)
        VALUES(?, ?, ?, ?)
    ''',(current_date, mileage, category, notes))
    connection.commit()

    print(f"Record added successfully: {category} at {mileage} km.")

def view_history():
    cursor.execute("SELECT * FROM history") #Ask for database info
    records = cursor.fetchall() #Save the results in a variable
    print("\n--- car Maintanace History ---")

    #printing every row
    for row in records:
        print(f"ID: {row[0]} | Date: {row[1]} | Mileage: {row[2]} km | Category: {row[3]}")
        print(f"Notes: {row[4]}")
        print("-" * 40) 
def main_menu():
    #create a loop until we stop it
    while True:
        print("\n=== CAR MAINTENANCE MENU ===")
        print("1. Add a new record")
        print("2. View history")
        print("3. Exit")
        choice = input("Enter your choice(1/2/3): ").strip() #waiting for you to choose an option

        if choice == '1':
            print("\n--- Adding New Record ---")
            mileage_input = input("Enter a mileage(km): ") #1.for the first option program let's you introduce new record
            mileage = int(mileage_input)

            category = input("Enter a category(e.g, DFP, Tires, Oil): ").strip()
            notes = input("Enter notes: ").strip()
            add_record(mileage, category, notes)
            
        elif choice == '2':
            view_history() #2.for the second option program shows history of car
            
        elif choice == '3':
            print("Exiting program. Drive safe!") #3.exit the program
            connection.close()
            break
            
        else:
            print("Invalid choice, please enter 1, 2, or 3") #typing error

main_menu()



