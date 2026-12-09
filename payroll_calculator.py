import math
import tkinter as tk
from tkinter import messagebox


DEDUCTION = 45.00


def calculate_pay(hours, hourly_rate):
    if not math.isfinite(hours) or not math.isfinite(hourly_rate):
        raise ValueError("Hours and hourly rate must be finite numbers.")
    if hours < 0 or hourly_rate < 0:
        raise ValueError("Hours and hourly rate must be zero or greater.")

    gross_pay = hours * hourly_rate
    net_pay = max(gross_pay - DEDUCTION, 0)
    return gross_pay, net_pay


def build_gui():
    gui = tk.Tk()
    gui.title("Payroll Calculator")
    gui.geometry("380x320")
    gui.resizable(False, False)

    name_entry = tk.Entry(gui, width=25)
    hours_entry = tk.Entry(gui, width=25)
    rate_entry = tk.Entry(gui, width=25)
    result_label = tk.Label(gui, text="", justify="left")

    def calculate():
        name = name_entry.get().strip()
        if not name:
            messagebox.showerror(
                "Missing employee name", "Enter the employee's name."
            )
            return

        try:
            hours = float(hours_entry.get())
            hourly_rate = float(rate_entry.get())
            gross_pay, net_pay = calculate_pay(hours, hourly_rate)
        except ValueError as error:
            messagebox.showerror(
                "Invalid payroll information",
                str(error) or "Enter valid numbers for hours and hourly rate.",
            )
            return

        result = (
            f"Employee: {name}\n"
            f"Gross pay: ${gross_pay:.2f}\n"
            f"Deduction: ${DEDUCTION:.2f}\n"
            f"Net pay: ${net_pay:.2f}"
        )
        if gross_pay < DEDUCTION:
            result += "\nThe deduction is not covered; net pay is $0.00."
        result_label.config(text=result)

    tk.Label(gui, text="Employee name:").grid(
        row=0, column=0, padx=12, pady=10, sticky="w"
    )
    name_entry.grid(row=0, column=1, padx=12, pady=10)

    tk.Label(gui, text="Hours worked:").grid(
        row=1, column=0, padx=12, pady=10, sticky="w"
    )
    hours_entry.grid(row=1, column=1, padx=12, pady=10)

    tk.Label(gui, text="Hourly rate ($):").grid(
        row=2, column=0, padx=12, pady=10, sticky="w"
    )
    rate_entry.grid(row=2, column=1, padx=12, pady=10)

    tk.Label(gui, text=f"Standard deduction: ${DEDUCTION:.2f}").grid(
        row=3, column=0, columnspan=2, padx=12, pady=8
    )
    tk.Button(gui, text="Calculate payroll", command=calculate).grid(
        row=4, column=0, columnspan=2, pady=8
    )

    result_label.grid(row=5, column=0, columnspan=2, padx=12, pady=8, sticky="w")
    return gui


if __name__ == "__main__":
    build_gui().mainloop()
