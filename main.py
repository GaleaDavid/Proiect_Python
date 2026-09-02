import os
import sqlite3
import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime

# Database setup
def init_db():
    connection = sqlite3.connect("car_log.db")
    cursor = connection.cursor()
    
    # History table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS history(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            record_date TEXT,
            mileage INTEGER,
            category TEXT,
            notes TEXT
        )
    ''')
    
    # Car parts table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS car_parts(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            part_name TEXT,
            part_price INTEGER,
            shop_name TEXT
        )
    ''')
    
    # Mechanics table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS mechanics(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            mechanic_name TEXT,
            phone_number TEXT,
            specialty TEXT,
            review INTEGER
        )
    ''')
    
    # Reminders table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS maintenance_reminders(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            repair_name TEXT,
            mileage_need INTEGER,
            limit_date TEXT
        )
    ''')
    
    connection.commit()
    connection.close()

# Load records into the history table
def load_history_data():
    for row in tree_history.get_children():
        tree_history.delete(row)
        
    connection = sqlite3.connect("car_log.db")
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM history")
    records = cursor.fetchall()
    connection.close()
    
    for row in records:
        tree_history.insert("", tk.END, values=row)

# Handle adding a new history record
def open_add_history_window():
    add_window = tk.Toplevel(window)
    add_window.title("Add Record")
    add_window.geometry("400x300")
    
    tk.Label(add_window, text="Mileage (km):").pack(pady=5)
    entry_mileage = tk.Entry(add_window)
    entry_mileage.pack(pady=5)
    
    tk.Label(add_window, text="Category (e.g., Oil, DPF, Tires):").pack(pady=5)
    entry_category = tk.Entry(add_window)
    entry_category.pack(pady=5)
    
    tk.Label(add_window, text="Notes:").pack(pady=5)
    entry_notes = tk.Entry(add_window)
    entry_notes.pack(pady=5)
    
    def save_record():
        mileage = entry_mileage.get()
        category = entry_category.get()
        notes = entry_notes.get()
        
        if not mileage.isdigit():
            messagebox.showerror("Input Error", "Mileage must be a valid number.", parent=add_window)
            return
            
        current_date = datetime.now().strftime("%Y-%m-%d %H:%M")
        
        connection = sqlite3.connect("car_log.db")
        cursor = connection.cursor()
        cursor.execute('''
            INSERT INTO history (record_date, mileage, category, notes)
            VALUES (?, ?, ?, ?)
        ''', (current_date, int(mileage), category, notes))
        connection.commit()
        connection.close()
        
        load_history_data()
        add_window.destroy()
        
    btn_save = tk.Button(add_window, text="Save", command=save_record, bg="#4CAF50", fg="white")
    btn_save.pack(pady=20)

# Handle deleting a selected record
def delete_history_record():
    selected_item = tree_history.selection()
    
    if not selected_item:
        messagebox.showwarning("Selection Error", "Please select a record to delete.")
        return
        
    record_id = tree_history.item(selected_item)["values"][0]
    
    connection = sqlite3.connect("car_log.db")
    cursor = connection.cursor()
    cursor.execute("DELETE FROM history WHERE id = ?", (record_id,))
    connection.commit()
    connection.close()
    
    load_history_data()

# Clear terminal output and initialize DB
os.system('cls' if os.name == 'nt' else 'clear')
init_db()

# --- GUI SETUP ---

# Main window configuration
window = tk.Tk()
window.title("Car Maintenance Manager")
window.geometry("850x550")
window.configure(padx=10, pady=10)

# Notebook for tabs
notebook = ttk.Notebook(window)
notebook.pack(expand=True, fill='both')

# --- Tab 1: History ---
tab_history = ttk.Frame(notebook)
notebook.add(tab_history, text='Repair History')

tk.Label(tab_history, text="Service & Repair History", font=("Arial", 14, "bold")).pack(pady=10)

cols_history = ("ID", "Date", "Mileage", "Category", "Notes")
tree_history = ttk.Treeview(tab_history, columns=cols_history, show="headings")

for col in cols_history:
    tree_history.heading(col, text=col)

tree_history.column("ID", width=30, anchor="center")
tree_history.column("Date", width=120, anchor="center")
tree_history.column("Mileage", width=80, anchor="center")
tree_history.column("Category", width=120)
tree_history.column("Notes", width=300)

tree_history.pack(fill='both', expand=True, padx=10, pady=10)

frame_hist_controls = tk.Frame(tab_history)
frame_hist_controls.pack(pady=10)

btn_add_hist = tk.Button(frame_hist_controls, text="Add New Record", command=open_add_history_window, width=20, bg="#4CAF50", fg="white")
btn_add_hist.grid(row=0, column=0, padx=10)

btn_del_hist = tk.Button(frame_hist_controls, text="Delete Selected", command=delete_history_record, width=20, bg="#f44336", fg="white")
btn_del_hist.grid(row=0, column=1, padx=10)

# --- Tab 2: Car Parts ---
tab_parts = ttk.Frame(notebook)
notebook.add(tab_parts, text='Car Parts')
tk.Label(tab_parts, text="Purchased Parts Database", font=("Arial", 14, "bold")).pack(pady=10)

# --- Tab 3: Mechanics ---
tab_mechanics = ttk.Frame(notebook)
notebook.add(tab_mechanics, text='Mechanics')
tk.Label(tab_mechanics, text="Mechanics Directory", font=("Arial", 14, "bold")).pack(pady=10)

# --- Tab 4: Reminders ---
tab_reminders = ttk.Frame(notebook)
notebook.add(tab_reminders, text='Reminders')
tk.Label(tab_reminders, text="Upcoming Maintenance", font=("Arial", 14, "bold")).pack(pady=10)

# Initial data load
load_history_data()

# Start main loop
window.mainloop()