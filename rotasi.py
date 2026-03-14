import tkinter as tk
from tkinter import messagebox

def tampilkan_rotasi(container):
    for widget in container.winfo_children(): widget.destroy()
    container.configure(bg="white")
    tk.Label(container, text="DINAMIKA ROTASI & TRANSLASI", 
             font=("Helvetica", 14, "bold"), bg="white", fg="#d35400").pack(pady=10)
    
    # Pilihan Mode
    mode = tk.StringVar(value="inersia")
    frame_mode = tk.Frame(container, bg="white")
    frame_mode.pack(pady=5)
    tk.Radiobutton(frame_mode, text="Momen Inersia (I)", variable=mode, value="inersia", bg="white").grid(row=0, column=0, padx=10)
    tk.Radiobutton(frame_mode, text="Torsi (τ)", variable=mode, value="torsi", bg="white").grid(row=0, column=1, padx=10)

    def create_input(label_text, placeholder=""):
        frame = tk.Frame(container, bg="white")
        frame.pack(fill="x", padx=50, pady=5)
        tk.Label(frame, text=label_text, font=("Helvetica", 10), bg="white").pack(side="left")
        entry = tk.Entry(frame, font=("Helvetica", 11), bd=2, relief="groove")
        entry.pack(side="right", expand=True, fill="x", padx=(10, 0))
        return entry

    e_1 = create_input("Massa (m) / Gaya (F):")
    e_2 = create_input("Jari-jari (r) / Lengan Gaya (L):")

    def hitung():
        try:
            val1 = float(e_1.get())
            val2 = float(e_2.get())
            
            if mode.get() == "inersia":
                # Rumus Inersia Partikel: I = m.r^2
                res = val1 * (val2**2)
                unit = "kg.m²"
                info = "Momen Inersia Partikel"
            else:
                # Rumus Torsi: τ = F.L (Asumsi tegak lurus)
                res = val1 * val2
                unit = "Nm"
                info = "Momen Gaya (Torsi)"
            
            label_hasil.config(text=f"{res:.2f} {unit}")
            label_info.config(text=info)
        except:
            messagebox.showerror("Error", "Input tidak valid!")

    tk.Button(container, text="HITUNG SEKARANG", font=("Helvetica", 11, "bold"), 
              bg="#d35400", fg="white", pady=10, width=20, command=hitung, 
              relief="flat", cursor="hand2").pack(pady=20)
    
    label_info = tk.Label(container, text="Hasil Analisis:", font=("Helvetica", 9), bg="white", fg="#7f8c8d")
    label_info.pack()
    label_hasil = tk.Label(container, text="0.00", font=("Helvetica", 24, "bold"), bg="white", fg="#2c3e50")
    label_hasil.pack()