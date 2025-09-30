# Program Name: Assignment3.py
# Course: IT3883/Section 01
# Student Name: Blayne Jarrett
# Assignment Number: Lab 3
# Due Date: 10/03/2025
# Purpose: Creates a graphical user interface for a MpG to KpL converter utilizing python's built in GUI package, tkinter
# Resources used: Youtube

import tkinter as tk

convrate = 0.425144  # 1 MPG -> Km/L

def on_mpg_change(*args):
    txt = mpg_var.get()
    try:
        mpg = float(txt)
        kpl = mpg * convrate
        result_var.set(f'{kpl:.4f} Km/L')
    except ValueError:
        result_var.set('')

root = tk.Tk()
root.title("MPG -> Km/L (trace)")

mpg_var = tk.StringVar()
mpg_var.trace_add("write", on_mpg_change)

tk.Label(root, text="MPG:").pack(padx=8, pady=(8,0))
tk.Entry(root, textvariable=mpg_var).pack(padx=8, pady=4)

result_var = tk.StringVar()
tk.Label(root, textvariable=result_var, font=("Helvetica", 14)).pack(padx=8, pady=8)

root.mainloop()
