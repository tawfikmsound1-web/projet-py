import tkinter as tk
from tkinter import messagebox
from database.models import get_employees, add_employee

class EmployeesPage:
    def __init__(self, root):
        self.root = root
        self.frame = tk.Frame(root, padx=12, pady=12)
        self.frame.pack(fill="both", expand=True)
        tk.Label(self.frame, text="Gestion Employés", font=("Arial", 20)).pack(pady=(0,10))

        form = tk.Frame(self.frame)
        form.pack(pady=6)
        tk.Label(form, text="Nom").grid(row=0, column=0, padx=6, pady=4)
        self.name_entry = tk.Entry(form, width=30)
        self.name_entry.grid(row=0, column=1, pady=4)

        tk.Label(form, text="Poste").grid(row=1, column=0, padx=6, pady=4)
        self.pos_entry = tk.Entry(form, width=30)
        self.pos_entry.grid(row=1, column=1, pady=4)

        tk.Button(form, text="Ajouter", bg="green", fg="white", command=self.add_employee).grid(row=2, column=0, columnspan=2, pady=8)

        self.list_frame = tk.Frame(self.frame)
        self.list_frame.pack(fill="both", expand=True, pady=8)

        tk.Button(self.frame, text="Retour", command=self.back).pack(pady=6)

        self.refresh()

    def refresh(self):
        for w in self.list_frame.winfo_children():
            w.destroy()
        emps = get_employees()
        if not emps:
            tk.Label(self.list_frame, text="Aucun employé.").pack()
            return
        for e in emps:
            eid, name, pos = e
            tk.Label(self.list_frame, text=f"{name} — {pos}").pack(anchor="w", padx=6, pady=2)

    def add_employee(self):
        name = self.name_entry.get().strip()
        pos = self.pos_entry.get().strip()
        if not name:
            messagebox.showerror("Erreur", "Nom obligatoire.")
            return
        add_employee(name, pos)
        self.name_entry.delete(0, "end")
        self.pos_entry.delete(0, "end")
        self.refresh()

    def back(self):
        from dashboard_page import DashboardPage
        self.frame.destroy()
        DashboardPage(self.root)