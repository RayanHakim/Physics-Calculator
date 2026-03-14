import tkinter as tk
from tkinter import messagebox

def tampilkan_archimedes(container):
    for widget in container.winfo_children(): widget.destroy()
    container.configure(bg="white")
    tk.Label(container, text="HUKUM ARCHIMEDES (Gaya Apung)", font=("Helvetica", 14, "bold"), bg="white", fg="#16a085").pack(pady=20)
    
    def create_input(label_text, def_val=""):
        frame = tk.Frame(container, bg="white")
        frame.pack(fill="x", padx=50, pady=5)
        tk.Label(frame, text=label_text, font=("Helvetica", 10), bg="white").pack(side="left")
        entry = tk.Entry(frame, font=("Helvetica", 11), bd=2, relief="groove")
        if def_val: entry.insert(0, def_val)
        entry.pack(side="right", expand=True, fill="x", padx=(10, 0))
        return entry

    e_rho = create_input("Massa Jenis Fluida (ρ):", "1000")
    e_g = create_input("Gravitasi (g):", "9.8")
    e_v = create_input("Volume Tercelup (V):")

    def hitung():
        try:
            res = float(e_rho.get()) * float(e_g.get()) * float(e_v.get())
            label_hasil.config(text=f"{res:.2f} Newton")
        except: messagebox.showerror("Error", "Input tidak valid!")

    tk.Button(container, text="HITUNG GAYA APUNG", font=("Helvetica", 11, "bold"), bg="#16a085", fg="white", pady=10, width=20, command=hitung, relief="flat").pack(pady=20)
    label_hasil = tk.Label(container, text="0.00 N", font=("Helvetica", 24, "bold"), bg="white", fg="#2c3e50")
    label_hasil.pack()