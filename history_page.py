import tkinter as tk
from database.models import get_history
from tkinter import ttk

class HistoryPage:
    def __init__(self, root):
        self.root = root
        self.frame = tk.Frame(root, padx=12, pady=12)
        self.frame.pack(fill="both", expand=True)
        tk.Label(self.frame, text="Historique", font=("Arial", 20)).pack(pady=(0,10))

        self.tree = ttk.Treeview(self.frame, columns=("id","action","timestamp"), show="headings")
        self.tree.heading("id", text="ID")
        self.tree.heading("action", text="Action")
        self.tree.heading("timestamp", text="Date / Heure")
        self.tree.pack(fill="both", expand=True, pady=8)

        tk.Button(self.frame, text="Retour", command=self.back).pack(pady=6)

        self.load()

    def load(self):
        for r in self.tree.get_children():
            self.tree.delete(r)
        for row in get_history():
            self.tree.insert("", "end", values=row)

    def back(self):
        from dashboard_page import DashboardPage
        self.frame.destroy()
        DashboardPage(self.root)