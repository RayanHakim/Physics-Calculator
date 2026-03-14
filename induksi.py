import tkinter as tk
from tkinter import messagebox
import math

def tampilkan_induksi(container):
    for widget in container.winfo_children(): widget.destroy()
    container.configure(bg="white")
    tk.Label(container, text="INDUKSI MAGNETIK (B)", 
             font=("Helvetica", 14, "bold"), bg="white", fg="#2c3e50").pack(pady=10)
    
    # Pilihan Jenis Kawat
    jenis = tk.StringVar(value="lurus")
    frame_opsi = tk.Frame(container, bg="white")
    frame_opsi.pack(pady=5)
    tk.Radiobutton(frame_opsi, text="Kawat Lurus", variable=jenis, value="lurus", bg="white").grid(row=0, column=0, padx=5)
    tk.Radiobutton(frame_opsi, text="Kawat Melingkar", variable=jenis, value="lingkar", bg="white").grid(row=0, column=1, padx=5)
    tk.Radiobutton(frame_opsi, text="Solenoida", variable=jenis, value="solenoida", bg="white").grid(row=0, column=2, padx=5)

    def create_input(label_text, def_val=""):
        frame = tk.Frame(container, bg="white")
        frame.pack(fill="x", padx=50, pady=5)
        tk.Label(frame, text=label_text, font=("Helvetica", 10), bg="white").pack(side="left")
        entry = tk.Entry(frame, font=("Helvetica", 11), bd=2, relief="groove")
        if def_val: entry.insert(0, def_val)
        entry.pack(side="right", expand=True, fill="x", padx=(10, 0))
        return entry

    e_i = create_input("Kuat Arus (I) - Ampere:")
    e_a = create_input("Jarak / Jari-jari (a/r) - meter:")
    e_n = create_input("Jumlah Lilitan (N) - Khusus Solenoida:", "1")
    e_l = create_input("Panjang (L) - Khusus Solenoida:", "1")

    # Ketetapan permeabilitas ruang hampa (mu_0 = 4pi * 10^-7)
    MU_0 = 4 * math.pi * 1e-7

    def hitung():
        try:
            I = float(e_i.get())
            a = float(e_a.get())
            mode = jenis.get()
            
            if mode == "lurus":
                # B = mu0 * I / (2 * pi * a)
                b = (MU_0 * I) / (2 * math.pi * a)
            elif mode == "lingkar":
                # B = mu0 * I / (2 * a)
                b = (MU_0 * I) / (2 * a)
            else:
                N = float(e_n.get())
                L = float(e_l.get())
                # B = mu0 * N * I / L
                b = (MU_0 * N * I) / L
            
            label_hasil.config(text=f"{b:.2e} Tesla")
        except:
            messagebox.showerror("Error", "Input tidak valid!")

    tk.Button(container, text="HITUNG INDUKSI", font=("Helvetica", 11, "bold"), 
              bg="#2c3e50", fg="#f1c40f", pady=10, width=20, command=hitung, 
              relief="flat", cursor="hand2").pack(pady=20)
    
    label_info = tk.Label(container, text="Kuat Medan Magnet (B):", font=("Helvetica", 9), bg="white", fg="#7f8c8d")
    label_info.pack()
    label_hasil = tk.Label(container, text="0.00 T", font=("Helvetica", 24, "bold"), bg="white", fg="#c0392b")
    label_hasil.pack()