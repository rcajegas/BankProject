import tkinter as tk
from tkinter import messagebox

class ReyvemBankApp:
    def __init__(self, root):
        self.root = root
        self.root.title("ReyvemBank")
        self.root.geometry("450x480")
        self.root.configure(bg="#0A3D62")  # Blue background

        self.balance = 0.0

        # Header
        tk.Label(
            root,
            text="ReyvemBank",
            font=("Arial", 20, "bold"),
            bg="#0A3D62",
            fg="white"
        ).pack(pady=10)

        # Account Holder
        tk.Label(root, text="Account Holder Name", bg="#0A3D62", fg="white").pack()
        self.name_entry = tk.Entry(root, width=30)
        self.name_entry.pack(pady=5)

        # Balance Display
        self.balance_label = tk.Label(
            root,
            text="Balance: $0.00",
            font=("Arial", 14),
            bg="#0A3D62",
            fg="white"
        )
        self.balance_label.pack(pady=15)

        # Deposit Section
        tk.Label(root, text="Deposit Amount", bg="#0A3D62", fg="white").pack()
        self.deposit_entry = tk.Entry(root)
        self.deposit_entry.pack()
        tk.Button(root, text="Deposit", width=25, command=self.deposit).pack(pady=5)

        # Withdraw Section
        tk.Label(root, text="Withdraw Amount", bg="#0A3D62", fg="white").pack()
        self.withdraw_entry = tk.Entry(root)
        self.withdraw_entry.pack()
        tk.Button(root, text="Withdraw", width=25, command=self.withdraw).pack(pady=5)

        # Transfer Section
        tk.Label(root, text="Transfer To (Name)", bg="#0A3D62", fg="white").pack()
        self.transfer_name_entry = tk.Entry(root)
        self.transfer_name_entry.pack()

        tk.Label(root, text="Transfer Amount", bg="#0A3D62", fg="white").pack()
        self.transfer_amount_entry = tk.Entry(root)
        self.transfer_amount_entry.pack()
        tk.Button(root, text="Transfer", width=25, command=self.transfer).pack(pady=10)

    def update_balance(self):
        self.balance_label.config(text=f"Balance: ${self.balance:.2f}")

    def deposit(self):
        try:
            amount = float(self.deposit_entry.get())
            if amount <= 0:
                raise ValueError
            self.balance += amount
            self.update_balance()
            messagebox.showinfo("ReyvemBank", "Deposit successful.")
            self.deposit_entry.delete(0, tk.END)
        except ValueError:
            messagebox.showerror("ReyvemBank", "Enter a valid deposit amount.")

    def withdraw(self):
        try:
            amount = float(self.withdraw_entry.get())
            if amount <= 0 or amount > self.balance:
                raise ValueError
            self.balance -= amount
            self.update_balance()
            messagebox.showinfo("ReyvemBank", "Withdrawal successful.")
            self.withdraw_entry.delete(0, tk.END)
        except ValueError:
            messagebox.showerror("ReyvemBank", "Invalid amount or insufficient funds.")

    def transfer(self):
        try:
            recipient = self.transfer_name_entry.get().strip()
            amount = float(self.transfer_amount_entry.get())

            if not recipient or amount <= 0 or amount > self.balance:
                raise ValueError

            self.balance -= amount
            self.update_balance()
            messagebox.showinfo(
                "ReyvemBank",
                f"Transferred ${amount:.2f} to {recipient}."
            )

            self.transfer_name_entry.delete(0, tk.END)
            self.transfer_amount_entry.delete(0, tk.END)

        except ValueError:
            messagebox.showerror("ReyvemBank", "Invalid transfer details or insufficient funds.")

# Run App
if __name__ == "__main__":
    root = tk.Tk()
    app = ReyvemBankApp(root)
    root.mainloop()
