import tkinter as tk
from tkinter import messagebox

def tampilkan_kalor(container):
    for widget in container.winfo_children(): widget.destroy()
    container.configure(bg="white")
    tk.Label(container, text="CALCULATE: KALOR (Q=mcΔT)", font=("Helvetica", 14, "bold"), bg="white", fg="#e67e22").pack(pady=20)
    
    def create_input(label_text):
        frame = tk.Frame(container, bg="white")
        frame.pack(fill="x", padx=50, pady=5)
        tk.Label(frame, text=label_text, font=("Helvetica", 10), bg="white").pack(side="left")
        entry = tk.Entry(frame, font=("Helvetica", 11), bd=2, relief="groove")
        entry.pack(side="right", expand=True, fill="x", padx=(10, 0))
        return entry

    entry_m = create_input("Massa (kg):")
    entry_c = create_input("Kalor Jenis (c):")
    entry_delta = create_input("Perubahan Suhu (ΔT):")

    def hitung():
        try:
            res = float(entry_m.get()) * float(entry_c.get()) * float(entry_delta.get())
            label_hasil.config(text=f"{res:.2f} Joule")
        except: messagebox.showerror("Error", "Input tidak valid!")

    tk.Button(container, text="HITUNG", font=("Helvetica", 11, "bold"), bg="#e67e22", fg="white", pady=10, width=20, command=hitung, relief="flat").pack(pady=20)
    label_hasil = tk.Label(container, text="0.00 J", font=("Helvetica", 24, "bold"), bg="white", fg="#2c3e50")
    label_hasil.pack()