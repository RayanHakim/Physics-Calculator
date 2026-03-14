import tkinter as tk
import math
from tkinter import messagebox

def tampilkan_relativitas(container):
    for widget in container.winfo_children(): widget.destroy()
    container.configure(bg="white")
    tk.Label(container, text="RELATIVITAS: DILATASI WAKTU", 
             font=("Helvetica", 14, "bold"), bg="white", fg="#2c3e50").pack(pady=10)
    
    tk.Label(container, text="Rumus: Δt = Δt0 / √(1 - v²/c²)", 
             font=("Helvetica", 9, "italic"), bg="white", fg="#7f8c8d").pack()

    def create_input(label_text, def_val=""):
        frame = tk.Frame(container, bg="white")
        frame.pack(fill="x", padx=50, pady=5)
        tk.Label(frame, text=label_text, font=("Helvetica", 10), bg="white").pack(side="left")
        entry = tk.Entry(frame, font=("Helvetica", 11), bd=2, relief="groove")
        if def_val: entry.insert(0, def_val)
        entry.pack(side="right", expand=True, fill="x", padx=(10, 0))
        return entry

    e_t0 = create_input("Waktu Diam (Δt0):")
    e_v = create_input("Kecepatan (v) dalam m/s:")
    e_c = create_input("Cahaya (c):", "3e8")

    def hitung():
        try:
            t0 = float(e_t0.get())
            v = float(e_v.get())
            c = float(e_c.get())
            
            # Faktor Lorentz
            gamma = 1 / math.sqrt(1 - (v**2 / c**2))
            t = t0 * gamma
            
            label_hasil.config(text=f"{t:.4f} Sekon")
            label_info.config(text=f"Waktu bertambah (melambat) sebanyak {((t/t0)-1)*100:.2f}%")
        except: messagebox.showerror("Error", "Input tidak valid atau v melebihi c!")

    tk.Button(container, text="HITUNG DILATASI", font=("Helvetica", 11, "bold"), 
              bg="black", fg="white", pady=10, width=20, command=hitung, 
              relief="flat", cursor="hand2").pack(pady=20)
    
    label_info = tk.Label(container, text="Hasil Waktu Relativistik:", font=("Helvetica", 9), bg="white")
    label_info.pack()
    label_hasil = tk.Label(container, text="0.00 s", font=("Helvetica", 24, "bold"), bg="white", fg="#c0392b")
    label_hasil.pack()