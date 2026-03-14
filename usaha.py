import tkinter as tk
import math
from tkinter import messagebox

def tampilkan_usaha(container):
    for widget in container.winfo_children(): widget.destroy()
    container.configure(bg="white")
    tk.Label(container, text="CALCULATE: USAHA (W = F.s.cos θ)", font=("Helvetica", 14, "bold"), bg="white", fg="#c0392b").pack(pady=15)

    def create_input(label_text, def_val=""):
        frame = tk.Frame(container, bg="white")
        frame.pack(fill="x", padx=50, pady=5)
        tk.Label(frame, text=label_text, font=("Helvetica", 10), bg="white").pack(side="left")
        entry = tk.Entry(frame, font=("Helvetica", 11), bd=2, relief="groove")
        if def_val: entry.insert(0, def_val)
        entry.pack(side="right", expand=True, fill="x", padx=(10, 0))
        return entry

    e_f = create_input("Gaya (F):")
    e_s = create_input("Jarak (s):")
    e_theta = create_input("Sudut (θ) - derajat:", "0")

    def hitung():
        try:
            f = float(e_f.get())
            s = float(e_s.get())
            theta = float(e_theta.get())
            # Convert derajat ke radian untuk math.cos
            rad = math.radians(theta)
            w = f * s * math.cos(rad)
            label_hasil.config(text=f"{w:.2f} Joule")
        except: messagebox.showerror("Error", "Input tidak valid!")

    tk.Button(container, text="HITUNG USAHA", bg="#c0392b", fg="white", font=("Helvetica", 10, "bold"), 
              command=hitung, relief="flat", pady=10, width=20).pack(pady=20)
    label_hasil = tk.Label(container, text="0.00 J", font=("Helvetica", 22, "bold"), bg="white", fg="#2c3e50")
    label_hasil.pack()