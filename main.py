# main.py
# This is the main file that runs the entire Clinic Queue System
# It contains the Login Page and the Dashboard

import tkinter as tk
from tkinter import ttk, messagebox
import database as db

# ─── FUNCTION 1: Login check ───
def handle_login():
    username = entry_username.get().strip()
    password = entry_password.get().strip()

    if username == "" or password == "":
        messagebox.showwarning("Empty Fields", "Please enter both username and password.")
        return

    if db.check_login(username, password):
        login_window.destroy()
        open_dashboard()
    else:
        messagebox.showerror("Login Failed", "Incorrect username or password.\nTry: admin / clinic123")

# ─── FUNCTION 2: Clear login fields ───
def clear_login():
    entry_username.delete(0, tk.END)
    entry_password.delete(0, tk.END)

# ─── FUNCTION 3: Open dashboard ───
def open_dashboard():
    global dashboard
    dashboard = tk.Tk()
    dashboard.title("Clinic Queue System - Dashboard")
    dashboard.geometry("1100x650")
    dashboard.configure(bg="#f0f4f8")
    build_dashboard(dashboard)
    dashboard.mainloop()

# ─── FUNCTION 4: Build the dashboard ───
def build_dashboard(window):
    # ── Top bar ──
    top_bar = tk.Frame(window, bg="#1a73e8", height=60)
    top_bar.pack(fill=tk.X)
    tk.Label(top_bar, text="🏥  Clinic Queue System - Freetown, Sierra Leone",
             bg="#1a73e8", fg="white",
             font=("Arial", 16, "bold")).pack(side=tk.LEFT, padx=20, pady=15)
    tk.Button(top_bar, text="Logout", bg="#d32f2f", fg="white",
              font=("Arial", 10), relief=tk.FLAT,
              command=lambda: logout(window)).pack(side=tk.RIGHT, padx=20, pady=15)

    # ── Search and filter bar ──
    filter_frame = tk.Frame(window, bg="#ffffff", pady=10)
    filter_frame.pack(fill=tk.X, padx=20, pady=(10, 0))

    tk.Label(filter_frame, text="Search:",
             bg="white", font=("Arial", 11)).grid(row=0, column=0, padx=5)
    global search_entry
    search_entry = tk.Entry(filter_frame, width=25, font=("Arial", 11))
    search_entry.grid(row=0, column=1, padx=5)
    tk.Button(filter_frame, text="Search", bg="#1a73e8", fg="white",
              font=("Arial", 10), command=perform_search).grid(row=0, column=2, padx=5)

    tk.Label(filter_frame, text="Gender:",
             bg="white", font=("Arial", 11)).grid(row=0, column=3, padx=10)
    global gender_filter
    gender_filter = ttk.Combobox(filter_frame, values=["All", "Male", "Female"],
                                  width=10, state="readonly")
    gender_filter.set("All")
    gender_filter.grid(row=0, column=4, padx=5)

    tk.Label(filter_frame, text="Status:",
             bg="white", font=("Arial", 11)).grid(row=0, column=5, padx=10)
    global status_filter
    status_filter = ttk.Combobox(filter_frame,
                                  values=["All", "Active", "Inactive", "Pending"],
                                  width=10, state="readonly")
    status_filter.set("All")
    status_filter.grid(row=0, column=6, padx=5)
    tk.Button(filter_frame, text="Filter", bg="#388e3c", fg="white",
              font=("Arial", 10), command=perform_filter).grid(row=0, column=7, padx=5)
    tk.Button(filter_frame, text="Show All", bg="#f57c00", fg="white",
              font=("Arial", 10), command=load_table).grid(row=0, column=8, padx=5)

    # ── Action buttons ──
    btn_frame = tk.Frame(window, bg="#f0f4f8", pady=8)
    btn_frame.pack(fill=tk.X, padx=20)
    tk.Button(btn_frame, text="➕ Add Patient", bg="#1a73e8", fg="white",
              font=("Arial", 10), command=open_add_patient).pack(side=tk.LEFT, padx=5)
    tk.Button(btn_frame, text="📊 View Charts", bg="#7b1fa2", fg="white",
              font=("Arial", 10), command=open_charts).pack(side=tk.LEFT, padx=5)
    tk.Button(btn_frame, text="📄 Generate PDF", bg="#c62828", fg="white",
              font=("Arial", 10), command=open_pdf_report).pack(side=tk.LEFT, padx=5)

    # ── Patient table ──
    table_frame = tk.Frame(window, bg="#f0f4f8")
    table_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)

    columns = ("ID", "Full Name", "Gender", "Age", "Complaint",
               "Contact", "Status", "Date Created")
    global tree
    tree = ttk.Treeview(table_frame, columns=columns, show="headings", height=20)

    for col in columns:
        tree.heading(col, text=col)
        tree.column(col, width=120, anchor=tk.CENTER)

    tree.column("ID", width=50)
    tree.column("Full Name", width=180)
    tree.column("Complaint", width=160)

    scrollbar = ttk.Scrollbar(table_frame, orient=tk.VERTICAL, command=tree.yview)
    tree.configure(yscrollcommand=scrollbar.set)
    scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
    tree.pack(fill=tk.BOTH, expand=True)

    # Colour rows by status
    tree.tag_configure("Active", background="#e8f5e9")
    tree.tag_configure("Inactive", background="#ffebee")
    tree.tag_configure("Pending", background="#fff8e1")

    load_table()

# ─── FUNCTION 5: Load all patients into table ───
def load_table():
    for row in tree.get_children():
        tree.delete(row)
    patients = db.get_all_patients()
    for p in patients:
        tree.insert("", tk.END, values=p, tags=(p[6],))

# ─── FUNCTION 6: Search patients ───
def perform_search():
    keyword = search_entry.get().strip()
    if keyword == "":
        load_table()
        return
    for row in tree.get_children():
        tree.delete(row)
    results = db.search_patients(keyword)
    for p in results:
        tree.insert("", tk.END, values=p, tags=(p[6],))

# ─── FUNCTION 7: Filter patients ───
def perform_filter():
    gender = gender_filter.get()
    status = status_filter.get()
    for row in tree.get_children():
        tree.delete(row)
    results = db.filter_patients(gender, status)
    for p in results:
        tree.insert("", tk.END, values=p, tags=(p[6],))

# ─── FUNCTION 8: Open add patient window ───
def open_add_patient():
    win = tk.Toplevel()
    win.title("Add New Patient")
    win.geometry("420x400")
    win.configure(bg="#f0f4f8")

    tk.Label(win, text="Add New Patient", font=("Arial", 14, "bold"),
             bg="#f0f4f8").pack(pady=10)

    fields = {}
    labels = ["Full Name", "Age", "Contact"]
    for label in labels:
        tk.Label(win, text=label, bg="#f0f4f8",
                 font=("Arial", 11)).pack(anchor=tk.W, padx=30)
        entry = tk.Entry(win, width=35, font=("Arial", 11))
        entry.pack(padx=30, pady=3)
        fields[label] = entry

    tk.Label(win, text="Gender", bg="#f0f4f8",
             font=("Arial", 11)).pack(anchor=tk.W, padx=30)
    gender_var = ttk.Combobox(win, values=["Male", "Female", "Other"],
                               width=33, state="readonly")
    gender_var.set("Male")
    gender_var.pack(padx=30, pady=3)

    tk.Label(win, text="Complaint", bg="#f0f4f8",
             font=("Arial", 11)).pack(anchor=tk.W, padx=30)
    complaint_entry = tk.Entry(win, width=35, font=("Arial", 11))
    complaint_entry.pack(padx=30, pady=3)

    tk.Label(win, text="Status", bg="#f0f4f8",
             font=("Arial", 11)).pack(anchor=tk.W, padx=30)
    status_var = ttk.Combobox(win, values=["Active", "Inactive", "Pending"],
                               width=33, state="readonly")
    status_var.set("Pending")
    status_var.pack(padx=30, pady=3)

    def save_patient():
        name = fields["Full Name"].get().strip()
        age = fields["Age"].get().strip()
        contact = fields["Contact"].get().strip()
        gender = gender_var.get()
        complaint = complaint_entry.get().strip()
        status = status_var.get()

        if not name or not age or not contact or not complaint:
            messagebox.showwarning("Missing Info", "Please fill in all fields.")
            return
        if not age.isdigit():
            messagebox.showwarning("Invalid Age", "Age must be a number.")
            return

        db.add_patient(name, gender, int(age), complaint, contact, status)
        messagebox.showinfo("Success", f"Patient {name} added successfully!")
        win.destroy()
        load_table()

    tk.Button(win, text="Save Patient", bg="#1a73e8", fg="white",
              font=("Arial", 11), command=save_patient).pack(pady=15)

# ─── FUNCTION 9: Open charts window ───
def open_charts():
    import charts
    charts.show_charts()

# ─── FUNCTION 10: Open PDF report window ───
def open_pdf_report():
    import pdf_report
    pdf_report.show_pdf_window()

# ─── FUNCTION 11: Logout ───
def logout(window):
    window.destroy()
    main()

# ─── FUNCTION 12: Main login window ───
def main():
    global login_window, entry_username, entry_password

    db.setup_database()

    login_window = tk.Tk()
    login_window.title("Clinic Queue System - Login")
    login_window.geometry("420x380")
    login_window.configure(bg="#f0f4f8")
    login_window.resizable(False, False)

    # Header
    header = tk.Frame(login_window, bg="#1a73e8", height=80)
    header.pack(fill=tk.X)
    tk.Label(header, text="🏥 Clinic Queue System",
             bg="#1a73e8", fg="white",
             font=("Arial", 18, "bold")).pack(pady=22)

    # Login form
    form = tk.Frame(login_window, bg="#f0f4f8")
    form.pack(pady=30)

    tk.Label(form, text="Username", bg="#f0f4f8",
             font=("Arial", 12)).grid(row=0, column=0, sticky=tk.W, pady=8)
    entry_username = tk.Entry(form, width=28, font=("Arial", 12))
    entry_username.grid(row=0, column=1, padx=10, pady=8)

    tk.Label(form, text="Password", bg="#f0f4f8",
             font=("Arial", 12)).grid(row=1, column=0, sticky=tk.W, pady=8)
    entry_password = tk.Entry(form, width=28, font=("Arial", 12), show="*")
    entry_password.grid(row=1, column=1, padx=10, pady=8)

    # Buttons
    btn_frame = tk.Frame(login_window, bg="#f0f4f8")
    btn_frame.pack()
    tk.Button(btn_frame, text="Login", bg="#1a73e8", fg="white",
              width=12, font=("Arial", 12),
              command=handle_login).grid(row=0, column=0, padx=10)
    tk.Button(btn_frame, text="Clear", bg="#757575", fg="white",
              width=12, font=("Arial", 12),
              command=clear_login).grid(row=0, column=1, padx=10)

    tk.Label(login_window, text="Default login: admin / clinic123",
             bg="#f0f4f8", fg="#888888",
             font=("Arial", 9)).pack(pady=15)

    login_window.mainloop()

# ─── Run the app ───
if __name__ == "__main__":
    main()