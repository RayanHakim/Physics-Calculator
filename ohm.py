import tkinter as tk
from tkinter import messagebox

def tampilkan_ohm(container):
    for widget in container.winfo_children(): widget.destroy()
    container.configure(bg="white")
    tk.Label(container, text="CALCULATE: HUKUM OHM (V=I.R)", font=("Helvetica", 14, "bold"), bg="white", fg="#f39c12").pack(pady=20)
    
    def create_input(label_text):
        frame = tk.Frame(container, bg="white")
        frame.pack(fill="x", padx=50, pady=5)
        tk.Label(frame, text=label_text, font=("Helvetica", 10), bg="white").pack(side="left")
        entry = tk.Entry(frame, font=("Helvetica", 11), bd=2, relief="groove")
        entry.pack(side="right", expand=True, fill="x", padx=(10, 0))
        return entry

    entry_i = create_input("Arus (I) Ampere:")
    entry_r = create_input("Hambatan (R) Ohm:")

    def hitung():
        try:
            res = float(entry_i.get()) * float(entry_r.get())
            label_hasil.config(text=f"{res:.2f} Volt")
        except: messagebox.showerror("Error", "Input tidak valid!")

    tk.Button(container, text="HITUNG", font=("Helvetica", 11, "bold"), bg="#f39c12", fg="white", pady=10, width=20, command=hitung, relief="flat").pack(pady=20)
    label_hasil = tk.Label(container, text="0.00 V", font=("Helvetica", 24, "bold"), bg="white", fg="#2c3e50")
    label_hasil.pack()