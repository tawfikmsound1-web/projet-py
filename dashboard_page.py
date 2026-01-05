import tkinter as tk
from tkinter import ttk
from database.models import get_items, get_suppliers, get_history, get_employees, get_tracking

class DashboardPage:
    def __init__(self, root):
        self.root = root
        self.build_ui()

    def build_ui(self):
        
        for w in self.root.winfo_children():
            w.destroy()

        header = tk.Frame(self.root, pady=10)
        header.pack(fill="x")
        tk.Label(header, text="Tableau de Bord", font=("Arial", 24, "bold")).pack()

        stats_frame = tk.Frame(self.root, padx=12, pady=8)
        stats_frame.pack(fill="x")

        items = get_items()
        suppliers = get_suppliers()
        employees = get_employees()
        history = get_history()
        tracking = get_tracking()

        tk.Label(stats_frame, text=f"Nombre d'articles: {len(items)}", font=("Arial", 12)).grid(row=0, column=0, sticky="w", padx=6, pady=3)
        tk.Label(stats_frame, text=f"Fournisseurs: {len(suppliers)}", font=("Arial", 12)).grid(row=0, column=1, sticky="w", padx=6, pady=3)
        tk.Label(stats_frame, text=f"Employés: {len(employees)}", font=("Arial", 12)).grid(row=0, column=2, sticky="w", padx=6, pady=3)
        tk.Label(stats_frame, text=f"Enregistrements historiques: {len(history)}", font=("Arial", 12)).grid(row=0, column=3, sticky="w", padx=6, pady=3)

        actions = tk.Frame(self.root, pady=12)
        actions.pack()

        tk.Button(actions, text="Articles", width=18, command=self.open_items).grid(row=0, column=0, padx=8, pady=6)
        tk.Button(actions, text="Fournisseurs", width=18, command=self.open_suppliers).grid(row=0, column=1, padx=8, pady=6)
        tk.Button(actions, text="Employés", width=18, command=self.open_employees).grid(row=0, column=2, padx=8, pady=6)
        tk.Button(actions, text="Bon d'Entrée", width=18, command=self.open_be).grid(row=1, column=0, padx=8, pady=6)
        tk.Button(actions, text="Bon de Sortie", width=18, command=self.open_bs).grid(row=1, column=1, padx=8, pady=6)
        tk.Button(actions, text="Suivi Matériel", width=18, command=self.open_follow).grid(row=1, column=2, padx=8, pady=6)
        tk.Button(actions, text="Historique", width=18, command=self.open_history).grid(row=2, column=1, padx=8, pady=10)

        footer = tk.Frame(self.root, pady=8)
        footer.pack(side="bottom", fill="x")
        tk.Label(footer, text="Droits d'auteur 2025", fg="gray").pack()

    def open_items(self):
        from items_page import ItemsPage
        self.root.winfo_children()[0].destroy() if False else None 
        ItemsPage(self.root)

    def open_suppliers(self):
        from suppliers_page import SuppliersPage
        SuppliersPage(self.root)

    def open_employees(self):
        from employees_page import EmployeesPage
        EmployeesPage(self.root)

    def open_be(self):
        from be_page import BEPage
        BEPage(self.root)

    def open_bs(self):
        from bs_page import BSPage
        BSPage(self.root)

    def open_follow(self):
        from follow_page import FollowPage
        FollowPage(self.root)

    def open_history(self):
        from history_page import HistoryPage
        HistoryPage(self.root)