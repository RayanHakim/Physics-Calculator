import tkinter as tk
from tkinter import messagebox

def tampilkan_massa_jenis(container):
    for widget in container.winfo_children(): widget.destroy()
    container.configure(bg="white")
    tk.Label(container, text="CALCULATE: MASSA JENIS (ρ)", font=("Helvetica", 14, "bold"), bg="white", fg="#9b59b6").pack(pady=20)
    
    def create_input(label_text):
        frame = tk.Frame(container, bg="white")
        frame.pack(fill="x", padx=50, pady=5)
        tk.Label(frame, text=label_text, font=("Helvetica", 10), bg="white").pack(side="left")
        entry = tk.Entry(frame, font=("Helvetica", 11), bd=2, relief="groove")
        entry.pack(side="right", expand=True, fill="x", padx=(10, 0))
        return entry

    entry_m = create_input("Massa (m):")
    entry_v = create_input("Volume (V):")

    def hitung():
        try:
            res = float(entry_m.get()) / float(entry_v.get())
            label_hasil.config(text=f"{res:.2f} kg/m³")
        except: messagebox.showerror("Error", "Input tidak valid!")

    tk.Button(container, text="HITUNG", font=("Helvetica", 11, "bold"), bg="#9b59b6", fg="white", pady=10, width=20, command=hitung, relief="flat").pack(pady=20)
    label_hasil = tk.Label(container, text="0.00", font=("Helvetica", 24, "bold"), bg="white", fg="#2c3e50")
    label_hasil.pack()