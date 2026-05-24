# DecodeLabs — Project 2: Expense Tracker (GUI Version)
# Author: Your Name | Batch: 2026
# Run with: python expense_tracker_gui.py

import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime

# ─────────────────────────────────────────
# STATE — lives outside all functions
# ─────────────────────────────────────────
expenses = []   # list of dicts: {desc, amount, cat, time}
total    = 0.0  # accumulator — same pattern as terminal version

# ─────────────────────────────────────────
# CORE LOGIC (same as terminal version)
# ─────────────────────────────────────────
def add_expense():
    """Phase 1→2→3: Input → Validate → Accumulate"""
    global total

    raw    = amt_var.get().strip()
    desc   = desc_var.get().strip() or cat_var.get()
    cat    = cat_var.get()

    # --- Phase 3: Defensive coding (try/except = Gatekeeper) ---
    try:
        amount = float(raw)
    except ValueError:
        status_var.set(f"[!] '{raw}' is not a valid number.")
        status_lbl.config(fg="#A32D2D")
        return

    if amount <= 0:
        status_var.set("[!] Amount must be greater than zero.")
        status_lbl.config(fg="#A32D2D")
        return

    # --- Phase 2: Accumulator pattern ---
    total += amount                        # total = total + amount
    expenses.append({
        "desc":   desc,
        "amount": amount,
        "cat":    cat,
        "time":   datetime.now().strftime("%H:%M"),
    })

    # Clear inputs
    amt_var.set("")
    desc_var.set("")

    # Update display
    refresh_list()
    refresh_stats()
    status_var.set(f"[+] Added Rs. {amount:.2f}  |  Running total: Rs. {total:.2f}")
    status_lbl.config(fg="#0F6E56")

def delete_selected():
    """Remove selected entry from list and subtract from total"""
    global total
    sel = listbox.curselection()
    if not sel:
        return
    idx = sel[0]
    removed = expenses.pop(idx)
    total -= removed["amount"]
    refresh_list()
    refresh_stats()
    status_var.set(f"[-] Removed Rs. {removed['amount']:.2f}")
    status_lbl.config(fg="#854F0B")

def clear_all():
    """Reset everything"""
    global total, expenses
    if not expenses:
        return
    if messagebox.askyesno("Clear all", "Remove all expenses and reset total?"):
        expenses.clear()
        total = 0.0
        refresh_list()
        refresh_stats()
        status_var.set("All entries cleared.")
        status_lbl.config(fg="#534AB7")

def refresh_list():
    """Rebuild the listbox from expenses[]"""
    listbox.delete(0, tk.END)
    for e in reversed(expenses):
        listbox.insert(tk.END,
            f"  {e['cat']:<10}  Rs. {e['amount']:>8.2f}   {e['desc']:<22}  {e['time']}"
        )

def refresh_stats():
    """Update the 3 stat labels"""
    count = len(expenses)
    avg   = (total / count) if count else 0.0
    total_var.set(f"Rs. {total:.2f}")
    count_var.set(str(count))
    avg_var.set(f"Rs. {avg:.2f}")

def export_txt():
    """Save a plain-text report"""
    if not expenses:
        messagebox.showinfo("Export", "No expenses to export.")
        return
    with open("expense_report.txt", "w") as f:
        f.write("================================\n")
        f.write("   DecodeLabs Expense Report    \n")
        f.write(f"   {datetime.now().strftime('%Y-%m-%d %H:%M')}\n")
        f.write("================================\n\n")
        for e in expenses:
            f.write(f"{e['time']}  [{e['cat']:<10}]  Rs. {e['amount']:>8.2f}  {e['desc']}\n")
        f.write("\n--------------------------------\n")
        f.write(f"Transactions : {len(expenses)}\n")
        f.write(f"Total Spent  : Rs. {total:.2f}\n")
        avg = total / len(expenses) if expenses else 0
        f.write(f"Average/item : Rs. {avg:.2f}\n")
        f.write("================================\n")
    status_var.set("Report saved to expense_report.txt")
    status_lbl.config(fg="#0F6E56")

# ─────────────────────────────────────────
# GUI SETUP
# ─────────────────────────────────────────
root = tk.Tk()
root.title("DecodeLabs — Expense Tracker")
root.geometry("600x580")
root.resizable(True, True)
root.configure(bg="#F8F8F6")

# Fonts
FONT_TITLE  = ("Helvetica", 14, "bold")
FONT_LABEL  = ("Helvetica", 11)
FONT_SMALL  = ("Helvetica", 9)
FONT_MONO   = ("Courier", 10)
FONT_STAT   = ("Helvetica", 16, "bold")

# ── Header ──────────────────────────────
hdr = tk.Frame(root, bg="#1D9E75", pady=12)
hdr.pack(fill="x")
tk.Label(hdr, text="Expense Tracker", font=("Helvetica", 16, "bold"),
         bg="#1D9E75", fg="white").pack()
tk.Label(hdr, text="DecodeLabs  |  Project 2  |  Batch 2026", font=FONT_SMALL,
         bg="#1D9E75", fg="#9FE1CB").pack()

# ── Stat row ────────────────────────────
stat_frame = tk.Frame(root, bg="#F0F0EE", pady=10)
stat_frame.pack(fill="x", padx=0)

def stat_col(parent, label, var_obj, color):
    f = tk.Frame(parent, bg="#F0F0EE")
    f.pack(side="left", expand=True)
    tk.Label(f, text=label, font=FONT_SMALL, bg="#F0F0EE",
             fg="#888").pack()
    tk.Label(f, textvariable=var_obj, font=FONT_STAT, bg="#F0F0EE",
             fg=color).pack()

total_var = tk.StringVar(value="Rs. 0.00")
count_var = tk.StringVar(value="0")
avg_var   = tk.StringVar(value="Rs. 0.00")

stat_col(stat_frame, "Total spent",   total_var, "#0F6E56")
stat_col(stat_frame, "Transactions",  count_var, "#185FA5")
stat_col(stat_frame, "Average",       avg_var,   "#854F0B")

sep = ttk.Separator(root, orient="horizontal")
sep.pack(fill="x")

# ── Input area ──────────────────────────
inp = tk.Frame(root, bg="#F8F8F6", padx=16, pady=12)
inp.pack(fill="x")

# Row 1: description
tk.Label(inp, text="Description", font=FONT_SMALL, bg="#F8F8F6",
         fg="#888").grid(row=0, column=0, sticky="w")
desc_var = tk.StringVar()
tk.Entry(inp, textvariable=desc_var, font=FONT_LABEL,
         width=28).grid(row=1, column=0, sticky="ew", padx=(0,8), pady=(2,8))

# Category dropdown
tk.Label(inp, text="Category", font=FONT_SMALL, bg="#F8F8F6",
         fg="#888").grid(row=0, column=1, sticky="w")
cat_var = tk.StringVar(value="General")
cats = ["General", "Food", "Transport", "Shopping", "Bills", "Other"]
cat_menu = ttk.Combobox(inp, textvariable=cat_var, values=cats,
                         width=12, state="readonly")
cat_menu.grid(row=1, column=1, sticky="ew", padx=(0,8), pady=(2,8))

# Row 2: amount + add button
tk.Label(inp, text="Amount (Rs.)", font=FONT_SMALL, bg="#F8F8F6",
         fg="#888").grid(row=2, column=0, sticky="w")
amt_var = tk.StringVar()
amt_entry = tk.Entry(inp, textvariable=amt_var, font=FONT_LABEL, width=14)
amt_entry.grid(row=3, column=0, sticky="w", padx=(0,8), pady=(2,0))
amt_entry.bind("<Return>", lambda e: add_expense())  # Enter key adds

add_btn = tk.Button(inp, text="+ Add Expense", font=FONT_LABEL,
                    bg="#1D9E75", fg="white", padx=14, pady=6,
                    relief="flat", cursor="hand2",
                    command=add_expense)
add_btn.grid(row=3, column=1, sticky="w", pady=(2,0))

inp.columnconfigure(0, weight=2)
inp.columnconfigure(1, weight=1)

# ── Status bar ──────────────────────────
status_var = tk.StringVar(value="Ready. Enter an expense above.")
status_lbl = tk.Label(root, textvariable=status_var, font=FONT_SMALL,
                       bg="#F8F8F6", fg="#555", anchor="w", padx=16, pady=4)
status_lbl.pack(fill="x")

ttk.Separator(root, orient="horizontal").pack(fill="x")

# ── List header ─────────────────────────
list_hdr = tk.Frame(root, bg="#F0F0EE", padx=16, pady=6)
list_hdr.pack(fill="x")
tk.Label(list_hdr, text="  Category       Amount     Description             Time",
         font=FONT_SMALL, bg="#F0F0EE", fg="#888",
         anchor="w").pack(side="left", fill="x", expand=True)

del_btn = tk.Button(list_hdr, text="Delete selected", font=FONT_SMALL,
                    bg="#F0F0EE", fg="#A32D2D", relief="flat",
                    cursor="hand2", command=delete_selected)
del_btn.pack(side="right")

clear_btn = tk.Button(list_hdr, text="Clear all", font=FONT_SMALL,
                      bg="#F0F0EE", fg="#854F0B", relief="flat",
                      cursor="hand2", command=clear_all)
clear_btn.pack(side="right", padx=8)

# ── Listbox with scrollbar ───────────────
list_frame = tk.Frame(root, bg="#F8F8F6", padx=16, pady=4)
list_frame.pack(fill="both", expand=True)

scrollbar = ttk.Scrollbar(list_frame)
scrollbar.pack(side="right", fill="y")

listbox = tk.Listbox(list_frame, font=FONT_MONO, bg="white",
                     fg="#2C2C2A", selectbackground="#B5D4F4",
                     selectforeground="#042C53", relief="flat",
                     bd=0, highlightthickness=1,
                     highlightcolor="#D3D1C7",
                     yscrollcommand=scrollbar.set,
                     activestyle="none")
listbox.pack(fill="both", expand=True)
scrollbar.config(command=listbox.yview)

# ── Footer ──────────────────────────────
footer = tk.Frame(root, bg="#F0F0EE", pady=8, padx=16)
footer.pack(fill="x", side="bottom")

export_btn = tk.Button(footer, text="Export report (.txt)", font=FONT_SMALL,
                       bg="#F0F0EE", fg="#185FA5", relief="flat",
                       cursor="hand2", command=export_txt)
export_btn.pack(side="right")

tk.Label(footer, text="Enter key = Add  |  Click entry then Delete to remove",
         font=FONT_SMALL, bg="#F0F0EE", fg="#888").pack(side="left")

# ── Start ────────────────────────────────
amt_entry.focus()
root.mainloop()