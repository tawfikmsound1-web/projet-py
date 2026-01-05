import tkinter as tk
from tkinter import messagebox
from database.models import get_suppliers, add_supplier

class SuppliersPage:
    def __init__(self, root):
        self.root = root
        self.frame = tk.Frame(root, padx=12, pady=12)
        self.frame.pack(fill="both", expand=True)
        tk.Label(self.frame, text="Gestion Fournisseurs", font=("Arial", 20)).pack(pady=(0,10))

        form = tk.Frame(self.frame)
        form.pack(pady=6)
        tk.Label(form, text="Nom").grid(row=0, column=0, padx=6, pady=4)
        self.name_entry = tk.Entry(form, width=30)
        self.name_entry.grid(row=0, column=1, pady=4)

        tk.Label(form, text="Contact").grid(row=1, column=0, padx=6, pady=4)
        self.contact_entry = tk.Entry(form, width=30)
        self.contact_entry.grid(row=1, column=1, pady=4)

        tk.Button(form, text="Ajouter", bg="green", fg="white", command=self.add_supplier).grid(row=2, column=0, columnspan=2, pady=8)

        self.list_frame = tk.Frame(self.frame)
        self.list_frame.pack(fill="both", expand=True, pady=8)

        tk.Button(self.frame, text="Retour", command=self.back).pack(pady=6)

        self.refresh()

    def refresh(self):
        for w in self.list_frame.winfo_children():
            w.destroy()
        suppliers = get_suppliers()
        if not suppliers:
            tk.Label(self.list_frame, text="Aucun fournisseur.").pack()
            return
        for s in suppliers:
            sid, name, contact = s
            row = tk.Frame(self.list_frame, pady=3)
            row.pack(fill="x")
            tk.Label(row, text=f"{name} — {contact}").pack(side="left", padx=6)

    def add_supplier(self):
        name = self.name_entry.get().strip()
        contact = self.contact_entry.get().strip()
        if not name:
            messagebox.showerror("Erreur", "Nom obligatoire.")
            return
        add_supplier(name, contact)
        self.name_entry.delete(0, "end")
        self.contact_entry.delete(0, "end")
        self.refresh()

    def back(self):
        from dashboard_page import DashboardPage
        self.frame.destroy()
        DashboardPage(self.root)