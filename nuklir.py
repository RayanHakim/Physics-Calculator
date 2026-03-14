import tkinter as tk
from tkinter import messagebox

def tampilkan_nuklir(container):
    for widget in container.winfo_children(): widget.destroy()
    container.configure(bg="white")
    tk.Label(container, text="ENERGI REAKSI NUKLIR (Fusi/Fisi)", 
             font=("Helvetica", 14, "bold"), bg="white", fg="#2c3e50").pack(pady=20)
    
    tk.Label(container, text="Rumus: E = Δm * 931 MeV", 
             font=("Helvetica", 9, "italic"), bg="white", fg="#7f8c8d").pack()

    def create_input(label_text):
        frame = tk.Frame(container, bg="white")
        frame.pack(fill="x", padx=50, pady=5)
        tk.Label(frame, text=label_text, font=("Helvetica", 10), bg="white").pack(side="left")
        entry = tk.Entry(frame, font=("Helvetica", 11), bd=2, relief="groove")
        entry.pack(side="right", expand=True, fill="x", padx=(10, 0))
        return entry

    e_m_awal = create_input("Total Massa Reaktan (sma):")
    e_m_akhir = create_input("Total Massa Produk (sma):")

    def hitung():
        try:
            m_awal = float(e_m_awal.get())
            m_akhir = float(e_m_akhir.get())
            
            # Defek Massa
            delta_m = m_awal - m_akhir
            
            # Energi dalam MeV (Mega Electron Volt)
            energi = delta_m * 931
            
            label_hasil.config(text=f"{energi:.2f} MeV")
            if energi > 0:
                label_info.config(text="Reaksi Eksotermik (Melepas Energi)", fg="green")
            else:
                label_info.config(text="Reaksi Endotermik (Menyerap Energi)", fg="red")
                
        except: messagebox.showerror("Error", "Input tidak valid! Gunakan angka (titik untuk desimal)")

    tk.Button(container, text="HITUNG ENERGI NUKLIR", font=("Helvetica", 11, "bold"), 
              bg="#2c3e50", fg="white", pady=10, width=20, command=hitung, 
              relief="flat", cursor="hand2").pack(pady=20)
    
    label_info = tk.Label(container, text="Hasil Perhitungan:", font=("Helvetica", 9), bg="white")
    label_info.pack()
    label_hasil = tk.Label(container, text="0.00 MeV", font=("Helvetica", 24, "bold"), bg="white", fg="#2c3e50")
    label_hasil.pack()