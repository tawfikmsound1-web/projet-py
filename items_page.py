import tkinter as tk
from tkinter import messagebox
from database.models import get_items, add_item, delete_item

class ItemsPage:
    def __init__(self, root):
        self.root = root
        self.frame = tk.Frame(root, padx=12, pady=12)
        self.frame.pack(fill="both", expand=True)
        tk.Label(self.frame, text="Gestion des Articles", font=("Arial", 20)).pack(pady=(0,10))

        form = tk.Frame(self.frame)
        form.pack(pady=8)

        tk.Label(form, text="Nom").grid(row=0, column=0, padx=6, pady=4, sticky="e")
        self.name_entry = tk.Entry(form, width=30)
        self.name_entry.grid(row=0, column=1, pady=4)

        tk.Label(form, text="Qté").grid(row=1, column=0, padx=6, pady=4, sticky="e")
        self.qty_entry = tk.Entry(form, width=10)
        self.qty_entry.grid(row=1, column=1, pady=4, sticky="w")

        tk.Label(form, text="Prix").grid(row=2, column=0, padx=6, pady=4, sticky="e")
        self.price_entry = tk.Entry(form, width=12)
        self.price_entry.grid(row=2, column=1, pady=4, sticky="w")

        tk.Button(form, text="Ajouter", bg="green", fg="white", command=self.add_item).grid(row=3, column=0, columnspan=2, pady=8)

        self.list_frame = tk.Frame(self.frame)
        self.list_frame.pack(fill="both", expand=True, pady=8)

        tk.Button(self.frame, text="Retour", command=self.back).pack(pady=6)

        self.refresh()

    def refresh(self):
        for w in self.list_frame.winfo_children():
            w.destroy()

        items = get_items()
        if not items:
            tk.Label(self.list_frame, text="Aucun article.").pack()
            return

        for it in items:
            iid, name, qty, price = it
            row = tk.Frame(self.list_frame, pady=4)
            row.pack(fill="x")
            tk.Label(row, text=f"{name} — Qté: {qty} — Prix: {price}").pack(side="left", padx=6)
            tk.Button(row, text="Supprimer", bg="red", fg="white", command=lambda i=iid: self.delete(i)).pack(side="right", padx=6)

    def add_item(self):
        name = self.name_entry.get().strip()
        try:
            qty = int(self.qty_entry.get())
            price = float(self.price_entry.get())
        except:
            messagebox.showerror("Erreur", "Quantité ou prix invalide.")
            return
        if not name:
            messagebox.showerror("Erreur", "Nom obligatoire.")
            return
        add_item(name, qty, price)
        self.name_entry.delete(0, "end")
        self.qty_entry.delete(0, "end")
        self.price_entry.delete(0, "end")
        self.refresh()

    def delete(self, item_id):
        if messagebox.askyesno("Confirmer", "Supprimer cet article ?"):
            delete_item(item_id)
            self.refresh()

    def back(self):
        from dashboard_page import DashboardPage
        self.frame.destroy()
        DashboardPage(self.root)