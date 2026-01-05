import tkinter as tk
from tkinter import messagebox
from database.models import add_tracking, get_tracking

class FollowPage:
    def __init__(self, root):
        self.root = root
        self.frame = tk.Frame(root, padx=12, pady=12)
        self.frame.pack(fill="both", expand=True)
        tk.Label(self.frame, text="Suivi Matériel (Non-consommable)", font=("Arial", 20)).pack(pady=(0,10))

        form = tk.Frame(self.frame)
        form.pack(pady=6)
        tk.Label(form, text="Nom matériel").grid(row=0, column=0, padx=6, pady=4)
        self.item_entry = tk.Entry(form, width=30)
        self.item_entry.grid(row=0, column=1, pady=4)

        tk.Label(form, text="Employé").grid(row=1, column=0, padx=6, pady=4)
        self.emp_entry = tk.Entry(form, width=30)
        self.emp_entry.grid(row=1, column=1, pady=4)

        tk.Label(form, text="Statut").grid(row=2, column=0, padx=6, pady=4)
        self.status_entry = tk.Entry(form, width=30)
        self.status_entry.grid(row=2, column=1, pady=4)

        tk.Button(form, text="Enregistrer", bg="blue", fg="white", command=self.add).grid(row=3, column=0, columnspan=2, pady=8)

        self.list_frame = tk.Frame(self.frame)
        self.list_frame.pack(fill="both", expand=True, pady=8)

        tk.Button(self.frame, text="Retour", command=self.back).pack(pady=6)

        self.refresh()

    def add(self):
        name = self.item_entry.get().strip()
        emp = self.emp_entry.get().strip()
        status = self.status_entry.get().strip()
        if not name or not emp:
            messagebox.showerror("Erreur", "Nom et employé requis.")
            return
        add_tracking(name, emp, status or "OK")
        self.item_entry.delete(0, "end")
        self.emp_entry.delete(0, "end")
        self.status_entry.delete(0, "end")
        self.refresh()

    def refresh(self):
        for w in self.list_frame.winfo_children():
            w.destroy()
        rows = get_tracking()
        if not rows:
            tk.Label(self.list_frame, text="Aucun enregistrement.").pack()
            return
        for r in rows:
            _, item_name, employee, status, ts = r
            tk.Label(self.list_frame, text=f"{item_name} — {employee} — {status} ({ts})").pack(anchor="w", padx=6, pady=2)

    def back(self):
        from dashboard_page import DashboardPage
        self.frame.destroy()
        DashboardPage(self.root)