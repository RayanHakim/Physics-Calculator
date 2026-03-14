import tkinter as tk
from tkinter import messagebox

def tampilkan_coulomb(container):
    for widget in container.winfo_children(): widget.destroy()
    container.configure(bg="white")
    tk.Label(container, text="HUKUM COULOMB", font=("Helvetica", 14, "bold"), bg="white", fg="#8e44ad").pack(pady=20)
    
    def create_input(label_text, def_val=""):
        frame = tk.Frame(container, bg="white")
        frame.pack(fill="x", padx=50, pady=2)
        tk.Label(frame, text=label_text, font=("Helvetica", 9), bg="white").pack(side="left")
        entry = tk.Entry(frame, font=("Helvetica", 10), bd=2, relief="groove")
        if def_val: entry.insert(0, def_val)
        entry.pack(side="right", expand=True, fill="x", padx=(10, 0))
        return entry

    e_k = create_input("Konstanta (k):", "9e9")
    e_q1 = create_input("Muatan 1 (q1):")
    e_q2 = create_input("Muatan 2 (q2):")
    e_r = create_input("Jarak (r):")

    def hitung():
        try:
            res = float(e_k.get()) * (float(e_q1.get()) * float(e_q2.get())) / (float(e_r.get())**2)
            label_hasil.config(text=f"{res:.2e} N")
        except: messagebox.showerror("Error", "Input salah atau Jarak nol!")

    tk.Button(container, text="HITUNG GAYA", font=("Helvetica", 11, "bold"), bg="#8e44ad", fg="white", pady=10, width=20, command=hitung, relief="flat").pack(pady=20)
    label_hasil = tk.Label(container, text="0.00 N", font=("Helvetica", 20, "bold"), bg="white", fg="#2c3e50")
    label_hasil.pack()