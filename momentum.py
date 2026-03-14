import tkinter as tk
from tkinter import messagebox

def tampilkan_momentum(container):
    for widget in container.winfo_children(): widget.destroy()
    container.configure(bg="white")
    tk.Label(container, text="MOMENTUM (p = m . v)", 
             font=("Helvetica", 14, "bold"), bg="white", fg="#27ae60").pack(pady=20)

    def create_input(label_text):
        frame = tk.Frame(container, bg="white")
        frame.pack(fill="x", padx=50, pady=5)
        tk.Label(frame, text=label_text, font=("Helvetica", 10), bg="white").pack(side="left")
        entry = tk.Entry(frame, font=("Helvetica", 11), bd=2, relief="groove")
        entry.pack(side="right", expand=True, fill="x", padx=(10, 0))
        return entry

    e_m = create_input("Massa (kg):")
    e_v = create_input("Kecepatan (v):")

    def hitung():
        try:
            p = float(e_m.get()) * float(e_v.get())
            label_hasil.config(text=f"{p:.2f} kg.m/s")
        except: messagebox.showerror("Error", "Input tidak valid!")

    tk.Button(container, text="HITUNG MOMENTUM", font=("Helvetica", 11, "bold"), 
              bg="#27ae60", fg="white", pady=10, width=20, command=hitung, 
              relief="flat").pack(pady=20)
    
    label_hasil = tk.Label(container, text="0.00 kg.m/s", font=("Helvetica", 24, "bold"), bg="white", fg="#2c3e50")
    label_hasil.pack()