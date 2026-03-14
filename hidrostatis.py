import tkinter as tk
from tkinter import messagebox

def tampilkan_hidrostatis(container):
    for widget in container.winfo_children(): widget.destroy()
    container.configure(bg="white")
    tk.Label(container, text="TEKANAN HIDROSTATIS (Ph = ρ.g.h)", font=("Helvetica", 14, "bold"), bg="white", fg="#16a085").pack(pady=15)

    def create_input(label_text, def_val=""):
        frame = tk.Frame(container, bg="white")
        frame.pack(fill="x", padx=50, pady=5)
        tk.Label(frame, text=label_text, font=("Helvetica", 10), bg="white").pack(side="left")
        entry = tk.Entry(frame, font=("Helvetica", 11), bd=2, relief="groove")
        if def_val: entry.insert(0, def_val)
        entry.pack(side="right", expand=True, fill="x", padx=(10, 0))
        return entry

    e_rho = create_input("Massa Jenis Air (ρ):", "1000")
    e_g = create_input("Gravitasi (g):", "9.8")
    e_h = create_input("Kedalaman (h):")

    def hitung():
        try:
            ph = float(e_rho.get()) * float(e_g.get()) * float(e_h.get())
            label_hasil.config(text=f"{ph:.2f} Pa")
        except: messagebox.showerror("Error", "Input salah!")

    tk.Button(container, text="HITUNG TEKANAN", bg="#16a085", fg="white", font=("Helvetica", 10, "bold"), 
              command=hitung, relief="flat", pady=10, width=20).pack(pady=20)
    label_hasil = tk.Label(container, text="0.00 Pa", font=("Helvetica", 22, "bold"), bg="white", fg="#2c3e50")
    label_hasil.pack()