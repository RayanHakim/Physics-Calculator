import tkinter as tk
from tkinter import messagebox
import math

def tampilkan_gerak_vertikal(container):
    for widget in container.winfo_children(): widget.destroy()
    container.configure(bg="white")
    tk.Label(container, text="GERAK VERTIKAL (GJB & GVA)", 
             font=("Helvetica", 14, "bold"), bg="white", fg="#2980b9").pack(pady=10)
    
    # Pilihan Mode
    mode = tk.StringVar(value="gjb")
    frame_mode = tk.Frame(container, bg="white")
    frame_mode.pack(pady=5)
    tk.Radiobutton(frame_mode, text="Jatuh Bebas (v0=0)", variable=mode, value="gjb", bg="white").grid(row=0, column=0, padx=10)
    tk.Radiobutton(frame_mode, text="Vertikal Atas", variable=mode, value="gva", bg="white").grid(row=0, column=1, padx=10)

    def create_input(label_text, def_val=""):
        frame = tk.Frame(container, bg="white")
        frame.pack(fill="x", padx=50, pady=5)
        tk.Label(frame, text=label_text, font=("Helvetica", 10), bg="white").pack(side="left")
        entry = tk.Entry(frame, font=("Helvetica", 11), bd=2, relief="groove")
        if def_val: entry.insert(0, def_val)
        entry.pack(side="right", expand=True, fill="x", padx=(10, 0))
        return entry

    e_v0 = create_input("Kecepatan Awal (v0) - m/s:", "0")
    e_h = create_input("Tinggi / Jarak (h) - m:")
    e_g = create_input("Gravitasi (g):", "9.8")

    def hitung():
        try:
            v0 = float(e_v0.get())
            h = float(e_h.get())
            g = float(e_g.get())
            
            if mode.get() == "gjb":
                # Rumus GJB: vt = sqrt(2 * g * h)
                vt = math.sqrt(2 * g * h)
                t = math.sqrt((2 * h) / g)
                res_txt = f"Kecepatan Akhir (vt): {vt:.2f} m/s\nWaktu Jatuh (t): {t:.2f} s"
            else:
                # Rumus GVA (Cari vt jika dilempar ke atas)
                # vt^2 = v0^2 - 2gh (Gunakan - karena melawan gravitasi)
                vt_sq = (v0**2) - (2 * g * h)
                if vt_sq < 0:
                    res_txt = "Benda tidak mencapai ketinggian tersebut!"
                else:
                    vt = math.sqrt(vt_sq)
                    h_max = (v0**2) / (2 * g)
                    res_txt = f"Kecepatan di h: {vt:.2f} m/s\nTinggi Maksimum: {h_max:.2f} m"
            
            label_hasil.config(text=res_txt)
        except:
            messagebox.showerror("Error", "Input tidak valid!")

    tk.Button(container, text="HITUNG GERAK", font=("Helvetica", 11, "bold"), 
              bg="#2980b9", fg="white", pady=10, width=20, command=hitung, 
              relief="flat", cursor="hand2").pack(pady=20)
    
    label_hasil = tk.Label(container, text="Hasil akan muncul di sini", font=("Helvetica", 10), 
                           bg="#ecf0f1", fg="#2c3e50", padx=10, pady=10, width=40)
    label_hasil.pack()