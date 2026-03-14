import tkinter as tk
from tkinter import messagebox

def tampilkan_potensial(container):
    for widget in container.winfo_children():
        widget.destroy()
    
    container.configure(bg="white")
    tk.Label(container, text="CALCULATE: ENERGI POTENSIAL", font=("Helvetica", 14, "bold"), 
             bg="white", fg="#f39c12").pack(pady=20)

    # Helper untuk membuat input yang rapi
    def create_input(label_text, default_val=""):
        frame = tk.Frame(container, bg="white")
        frame.pack(fill="x", padx=50, pady=5)
        tk.Label(frame, text=label_text, font=("Helvetica", 10), bg="white").pack(side="left")
        entry = tk.Entry(frame, font=("Helvetica", 11), bd=2, relief="groove")
        if default_val:
            entry.insert(0, default_val)
        entry.pack(side="right", expand=True, fill="x", padx=(10, 0))
        return entry

    entry_m = create_input("Massa (kg):")
    entry_h = create_input("Ketinggian (h):")
    entry_g = create_input("Gravitasi (g):", "9.8")

    def hitung():
        try:
            m = float(entry_m.get())
            h = float(entry_h.get())
            g = float(entry_g.get())
            ep = m * g * h
            label_hasil.config(text=f"{ep:.2f} Joule")
            label_info.config(text="Energi Potensial Terhitung")
        except ValueError:
            messagebox.showerror("Error", "Input harus berupa angka!")

    tk.Button(container, text="HITUNG SEKARANG", font=("Helvetica", 11, "bold"), 
              bg="#f1c40f", fg="white", pady=10, width=20, command=hitung, 
              relief="flat", cursor="hand2").pack(pady=30)

    label_info = tk.Label(container, text="Hasil Perhitungan:", font=("Helvetica", 9), bg="white", fg="#95a5a6")
    label_info.pack()
    label_hasil = tk.Label(container, text="0.00 Joule", font=("Helvetica", 24, "bold"), bg="white", fg="#2c3e50")
    label_hasil.pack()