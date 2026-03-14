import tkinter as tk
from tkinter import messagebox

def tampilkan_gaya(container):
    for widget in container.winfo_children(): widget.destroy()
    container.configure(bg="white")
    tk.Label(container, text="CALCULATE: GAYA (F = m . a)", 
             font=("Helvetica", 14, "bold"), bg="white", fg="#1abc9c").pack(pady=20)
    
    def create_input(label_text):
        frame = tk.Frame(container, bg="white")
        frame.pack(fill="x", padx=50, pady=5)
        tk.Label(frame, text=label_text, font=("Helvetica", 10), bg="white").pack(side="left")
        entry = tk.Entry(frame, font=("Helvetica", 11), bd=2, relief="groove")
        entry.pack(side="right", expand=True, fill="x", padx=(10, 0))
        return entry

    entry_m = create_input("Massa (kg):")
    entry_a = create_input("Percepatan (a):")

    def hitung():
        try:
            res = float(entry_m.get()) * float(entry_a.get())
            label_hasil.config(text=f"{res:.2f} Newton")
        except: messagebox.showerror("Error", "Input tidak valid!")

    tk.Button(container, text="HITUNG GAYA", font=("Helvetica", 11, "bold"), 
              bg="#1abc9c", fg="white", pady=10, width=20, command=hitung, 
              relief="flat", cursor="hand2").pack(pady=20)

    label_hasil = tk.Label(container, text="0.00 N", font=("Helvetica", 24, "bold"), 
                           bg="white", fg="#2c3e50")
    label_hasil.pack()