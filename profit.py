import tkinter as tk
from tkinter import messagebox
import matplotlib.pyplot as plt

# ==========================
# Calculation Function
# ==========================
def calculate():
    try:
        global monthly_revenue_val, gst_amount_val, revenue_after_gst_val
        global total_expenses_val, profit_val, risk_label_widget

        investment = float(initial_investment.get())
        initial_expense = float(initial_expense_entry.get())
        price = float(product_price.get())
        customers = float(daily_customers.get())
        gst_rate = float(gst.get())
        monthly_expenses_val = float(monthly_expenses.get())
        rent_val = float(rent.get())

        # Revenue
        monthly_revenue_val = price * customers * 30

        # GST
        gst_amount_val = monthly_revenue_val * (gst_rate / 100)
        revenue_after_gst_val = monthly_revenue_val - gst_amount_val

        # Expenses
        total_expenses_val = monthly_expenses_val + rent_val

        # Profit
        profit_val = revenue_after_gst_val - total_expenses_val

        # Break-even
        total_investment = investment + initial_expense
        if profit_val > 0:
            break_even_text = f"{total_investment / profit_val:.1f} months"
        else:
            break_even_text = "Not achievable"

        # Risk Level + Color
        if profit_val <= 0:
            risk = "High Risk 🔴"
            risk_color = "red"
        elif profit_val < (0.2 * monthly_revenue_val):
            risk = "Medium Risk 🟠"
            risk_color = "orange"
        else:
            risk = "Low Risk 🟢"
            risk_color = "green"

        # Set results
        monthly_revenue_var.set(f"₹{monthly_revenue_val:.2f}")
        gst_amount_var.set(f"₹{gst_amount_val:.2f}")
        revenue_after_gst_var.set(f"₹{revenue_after_gst_val:.2f}")
        total_expenses_var.set(f"₹{total_expenses_val:.2f}")
        profit_var.set(f"₹{profit_val:.2f}")
        break_even_var.set(break_even_text)
        risk_var.set(risk)

        # Apply color
        risk_label_widget.config(fg=risk_color)

    except ValueError:
        messagebox.showerror("Error", "Please enter valid numbers")


# ==========================
# Graph Function
# ==========================
def show_graph():
    try:
        labels = ["Revenue", "GST", "Expenses", "Profit"]
        values = [monthly_revenue_val, gst_amount_val, total_expenses_val, profit_val]

        plt.figure(figsize=(8, 5))
        bars = plt.bar(labels, values)

        # Add values on bars
        for bar in bars:
            yval = bar.get_height()
            plt.text(bar.get_x() + bar.get_width()/2, yval,
                     f"₹{yval:.0f}",
                     ha='center', va='bottom')

        plt.title("Startup Financial Overview")
        plt.ylabel("Amount (₹)")
        plt.grid(axis='y', linestyle='--', alpha=0.7)

        plt.show()

    except NameError:
        messagebox.showwarning("Warning", "Please calculate first!")


# ==========================
# Clear Function
# ==========================
def clear_all():
    for entry in [initial_investment, initial_expense_entry, product_price,
                  daily_customers, gst, monthly_expenses, rent]:
        entry.delete(0, tk.END)

    for var in [monthly_revenue_var, gst_amount_var, revenue_after_gst_var,
                total_expenses_var, profit_var, break_even_var, risk_var]:
        var.set("")


# ==========================
# GUI Setup
# ==========================
root = tk.Tk()
root.title("Mini Startup Profit Simulator")
root.state("zoomed")
root.configure(bg="#1e1e2f")

# Title
tk.Label(root, text="Mini Startup Profit Simulator",
         font=("Segoe UI", 20, "bold"),
         fg="white", bg="#1e1e2f").pack(pady=20)

main_frame = tk.Frame(root, bg="#1e1e2f")
main_frame.pack(expand=True, fill="both")

container = tk.Frame(main_frame, bg="#1e1e2f")
container.pack(expand=True)

# ==========================
# INPUT SECTION
# ==========================
input_frame = tk.Frame(container, bg="#2b2b3c", padx=30, pady=30)
input_frame.pack(side="left", padx=40)

style_label = {"bg": "#2b2b3c", "fg": "white", "font": ("Segoe UI", 12)}
style_entry = {"font": ("Segoe UI", 12), "width": 20}

fields = [
    ("Initial Investment (₹)", "initial_investment"),
    ("Initial Expenses (₹)", "initial_expense_entry"),
    ("Product Price (₹)", "product_price"),
    ("Daily Customers", "daily_customers"),
    ("GST (%)", "gst"),
    ("Monthly Expenses (₹)", "monthly_expenses"),
    ("Monthly Rent (₹)", "rent")
]

entries = {}

for i, (label, var_name) in enumerate(fields):
    tk.Label(input_frame, text=label, **style_label).grid(row=i, column=0, pady=10, sticky="w")
    entry = tk.Entry(input_frame, **style_entry)
    entry.grid(row=i, column=1, padx=10)
    entries[var_name] = entry

initial_investment = entries["initial_investment"]
initial_expense_entry = entries["initial_expense_entry"]
product_price = entries["product_price"]
daily_customers = entries["daily_customers"]
gst = entries["gst"]
monthly_expenses = entries["monthly_expenses"]
rent = entries["rent"]

# ==========================
# RESULT SECTION
# ==========================
result_frame = tk.Frame(container, bg="#2b2b3c", padx=30, pady=30)
result_frame.pack(side="left", padx=40)

result_style_label = {"bg": "#2b2b3c", "fg": "white", "font": ("Segoe UI", 12)}
result_style_box = {
    "bg": "#1e1e2f",
    "fg": "#00FFCC",
    "font": ("Segoe UI", 12, "bold"),
    "width": 22,
    "anchor": "w",
    "relief": "solid",
    "bd": 1,
    "padx": 6,
    "pady": 4
}

monthly_revenue_var = tk.StringVar()
gst_amount_var = tk.StringVar()
revenue_after_gst_var = tk.StringVar()
total_expenses_var = tk.StringVar()
profit_var = tk.StringVar()
break_even_var = tk.StringVar()
risk_var = tk.StringVar()

results = [
    ("Monthly Revenue", monthly_revenue_var),
    ("GST Amount", gst_amount_var),
    ("Revenue After GST", revenue_after_gst_var),
    ("Total Expenses", total_expenses_var),
    ("Monthly Profit", profit_var),
    ("Break-even", break_even_var),
    ("Risk Level", risk_var)
]

risk_label_widget = None  # IMPORTANT

for i, (text, var) in enumerate(results):
    tk.Label(result_frame, text=text, **result_style_label).grid(row=i, column=0, pady=10, sticky="w")

    if text == "Risk Level":
        risk_label_widget = tk.Label(result_frame, textvariable=var, **result_style_box)
        risk_label_widget.grid(row=i, column=1, padx=10)
    else:
        tk.Label(result_frame, textvariable=var, **result_style_box).grid(row=i, column=1, padx=10)

# ==========================
# BUTTONS
# ==========================
button_frame = tk.Frame(root, bg="#1e1e2f")
button_frame.pack(pady=20)

tk.Button(button_frame, text="Analyze Business", command=calculate,
          bg="#4CAF50", fg="white", font=("Segoe UI", 12, "bold"),
          padx=15, pady=8).grid(row=0, column=0, padx=10)

tk.Button(button_frame, text="Show Graph", command=show_graph,
          bg="#2196F3", fg="white", font=("Segoe UI", 12, "bold"),
          padx=15, pady=8).grid(row=0, column=1, padx=10)

tk.Button(button_frame, text="Clear", command=clear_all,
          bg="#F44336", fg="white", font=("Segoe UI", 12, "bold"),
          padx=15, pady=8).grid(row=0, column=2, padx=10)

root.mainloop()