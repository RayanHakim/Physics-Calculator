import tkinter as tk
import math
from tkinter import messagebox

def tampilkan_kinematika(container):
    for widget in container.winfo_children(): widget.destroy()
    container.configure(bg="white")
    tk.Label(container, text="VEKTOR & KINEMATIKA", 
             font=("Helvetica", 14, "bold"), bg="white", fg="#e74c3c").pack(pady=10)
    
    # --- BAGIAN 1: VEKTOR (Pythagoras) ---
    tk.Label(container, text="1. Resultan Vektor (Siku-siku)", font=("Helvetica", 10, "bold"), bg="white").pack(pady=5)
    
    frame_v = tk.Frame(container, bg="white")
    frame_v.pack()
    
    tk.Label(frame_v, text="Vx:", bg="white").grid(row=0, column=0)
    e_vx = tk.Entry(frame_v, width=10, bd=2, relief="groove")
    e_vx.grid(row=0, column=1, padx=5)
    
    tk.Label(frame_v, text="Vy:", bg="white").grid(row=0, column=2)
    e_vy = tk.Entry(frame_v, width=10, bd=2, relief="groove")
    e_vy.grid(row=0, column=3, padx=5)

    def hitung_vektor():
        try:
            res = math.sqrt(float(e_vx.get())**2 + float(e_vy.get())**2)
            lbl_v.config(text=f"R = {res:.2f}")
        except: messagebox.showerror("Error", "Input Vektor salah!")

    tk.Button(container, text="Hitung Resultan", bg="#e74c3c", fg="white", command=hitung_vektor).pack(pady=5)
    lbl_v = tk.Label(container, text="R = 0", font=("Helvetica", 12, "bold"), bg="white", fg="#2c3e50")
    lbl_v.pack()

    tk.Canvas(container, height=2, bg="#ecf0f1", highlightthickness=0).pack(fill="x", pady=10, padx=50)

    # --- BAGIAN 2: KECEPATAN VS PERLAJUAN ---
    tk.Label(container, text="2. Kecepatan (Vektor) vs Perlajuan (Skalar)", font=("Helvetica", 10, "bold"), bg="white").pack(pady=5)
    
    def create_input(label_text):
        frame = tk.Frame(container, bg="white")
        frame.pack(fill="x", padx=60, pady=2)
        tk.Label(frame, text=label_text, font=("Helvetica", 9), bg="white").pack(side="left")
        entry = tk.Entry(frame, font=("Helvetica", 10), bd=2, relief="groove")
        entry.pack(side="right", expand=True, fill="x", padx=(10, 0))
        return entry

    e_s = create_input("Total Jarak/Perpindahan (m):")
    e_t = create_input("Waktu Total (s):")

    def hitung_kin():
        try:
            val = float(e_s.get()) / float(e_t.get())
            lbl_k.config(text=f"v = {val:.2f} m/s")
        except: messagebox.showerror("Error", "Input salah!")

    tk.Button(container, text="Hitung v", bg="#c0392b", fg="white", command=hitung_kin).pack(pady=10)
    lbl_k = tk.Label(container, text="v = 0.00 m/s", font=("Helvetica", 18, "bold"), bg="white", fg="#2c3e50")
    lbl_k.pack()