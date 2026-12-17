"""Desktop user interface for BMI Calculator Pro."""
import tkinter as tk
from tkinter import ttk, messagebox
from .core import calculate_bmi
from .database import HistoryDatabase

BG = "#101827"
PANEL = "#182438"
ACCENT = "#42d6b5"
TEXT = "#edf4ff"
MUTED = "#9aabc2"

class BMICalculatorApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("BMI Calculator Pro")
        self.geometry("760x650")
        self.minsize(680, 590)
        self.configure(bg=BG)
        self.db = HistoryDatabase()
        self.unit = tk.StringVar(value="Metric")
        self._style()
        self._build()
        self.refresh_history()

    def _style(self):
        style = ttk.Style(self)
        style.theme_use("clam")
        style.configure("Treeview", background=PANEL, foreground=TEXT,
                        fieldbackground=PANEL, rowheight=28, borderwidth=0)
        style.configure("Treeview.Heading", background="#24344d",
                        foreground=TEXT, font=("Segoe UI", 9, "bold"))
        style.map("Treeview", background=[("selected", "#285d66")])

    def _label(self, parent, text, size=10, color=TEXT, bold=False):
        return tk.Label(parent, text=text, bg=parent["bg"], fg=color,
                        font=("Segoe UI", size, "bold" if bold else "normal"))

    def _build(self):
        header = tk.Frame(self, bg=BG)
        header.pack(fill="x", padx=30, pady=(24, 16))
        self._label(header, "BMI CALCULATOR PRO", 22, ACCENT, True).pack(anchor="w")
        self._label(header, "A clean, private and easy-to-use health indicator", 10, MUTED).pack(anchor="w", pady=(4, 0))

        panel = tk.Frame(self, bg=PANEL, padx=22, pady=18)
        panel.pack(fill="x", padx=30)
        top = tk.Frame(panel, bg=PANEL)
        top.pack(fill="x")
        self._label(top, "Your measurements", 13, TEXT, True).pack(side="left")
        unit_menu = ttk.Combobox(top, textvariable=self.unit, values=["Metric", "Imperial"],
                                 state="readonly", width=12)
        unit_menu.pack(side="right")
        unit_menu.bind("<<ComboboxSelected>>", self._unit_changed)

        fields = tk.Frame(panel, bg=PANEL)
        fields.pack(fill="x", pady=(18, 10))
        self.weight_label = self._label(fields, "Weight (kg)", 9, MUTED)
        self.weight_label.grid(row=0, column=0, sticky="w", padx=(0, 14))
        self.height_label = self._label(fields, "Height (cm)", 9, MUTED)
        self.height_label.grid(row=0, column=1, sticky="w")
        self.weight_entry = self._entry(fields)
        self.weight_entry.grid(row=1, column=0, sticky="ew", padx=(0, 14), pady=(6, 0))
        self.height_entry = self._entry(fields)
        self.height_entry.grid(row=1, column=1, sticky="ew", pady=(6, 0))
        fields.columnconfigure((0, 1), weight=1)

        tk.Button(panel, text="Calculate BMI", command=self.calculate,
                  bg=ACCENT, fg="#08221f", activebackground="#6be8ce",
                  relief="flat", cursor="hand2", font=("Segoe UI", 10, "bold"),
                  padx=18, pady=10).pack(anchor="w", pady=(12, 0))

        result = tk.Frame(self, bg=PANEL, padx=22, pady=18)
        result.pack(fill="x", padx=30, pady=16)
        self._label(result, "YOUR RESULT", 9, MUTED, True).pack(anchor="w")
        self.bmi_value = self._label(result, "—", 34, ACCENT, True)
        self.bmi_value.pack(anchor="w", pady=(4, 0))
        self.category = self._label(result, "Enter your measurements to begin.", 12, TEXT, True)
        self.category.pack(anchor="w")
        self.range_label = self._label(result, "", 9, MUTED)
        self.range_label.pack(anchor="w", pady=(8, 0))

        history_frame = tk.Frame(self, bg=BG)
        history_frame.pack(fill="both", expand=True, padx=30, pady=(0, 20))
        self._label(history_frame, "Recent history", 12, TEXT, True).pack(anchor="w", pady=(0, 8))
        columns = ("date", "weight", "height", "bmi", "category")
        self.tree = ttk.Treeview(history_frame, columns=columns, show="headings", height=5)
        headings = {"date": "Date", "weight": "Weight (kg)", "height": "Height (cm)",
                    "bmi": "BMI", "category": "Category"}
        widths = {"date": 150, "weight": 90, "height": 90, "bmi": 65, "category": 160}
        for col in columns:
            self.tree.heading(col, text=headings[col])
            self.tree.column(col, width=widths[col], anchor="center")
        self.tree.pack(fill="both", expand=True)
        footer = self._label(self, "BMI is a screening tool and does not replace professional medical advice.",
                             8, MUTED)
        footer.pack(pady=(0, 12))

    def _entry(self, parent):
        return tk.Entry(parent, bg="#24344d", fg=TEXT, insertbackground=TEXT,
                        relief="flat", font=("Segoe UI", 11), width=20)

    def _unit_changed(self, _event=None):
        imperial = self.unit.get() == "Imperial"
        self.weight_label.config(text="Weight (lb)" if imperial else "Weight (kg)")
        self.height_label.config(text="Height (in)" if imperial else "Height (cm)")

    def calculate(self):
        try:
            weight = float(self.weight_entry.get().strip())
            height = float(self.height_entry.get().strip())
            if self.unit.get() == "Imperial":
                weight *= 0.45359237
                height *= 2.54
            result = calculate_bmi(weight, height)
        except ValueError as exc:
            messagebox.showerror("Invalid input", str(exc) if str(exc) else "Please enter valid numbers.")
            return
        except Exception as exc:
            messagebox.showerror("Invalid input", str(exc))
            return

        self.bmi_value.config(text=f"{result.value:.1f}")
        self.category.config(text=result.category)
        self.range_label.config(
            text=f"Healthy adult reference weight range: {result.healthy_weight_range[0]}–{result.healthy_weight_range[1]} kg"
        )
        self.db.add(weight, height, result.value, result.category)
        self.refresh_history()

    def refresh_history(self):
        for item in self.tree.get_children():
            self.tree.delete(item)
        for row in self.db.recent(30):
            date, weight, height, bmi, category = row
            self.tree.insert("", "end", values=(date.replace("T", " "), f"{weight:.1f}",
                                                f"{height:.1f}", f"{bmi:.1f}", category))

def main():
    BMICalculatorApp().mainloop()

if __name__ == "__main__":
    main()
