import tkinter as tk
from tkinter import messagebox

def tampilkan_atom(container):
    for widget in container.winfo_children(): widget.destroy()
    container.configure(bg="white")
    tk.Label(container, text="STRUKTUR & INTI ATOM", 
             font=("Helvetica", 14, "bold"), bg="white", fg="#16a085").pack(pady=10)
    
    def create_input(label_text, def_val=""):
        frame = tk.Frame(container, bg="white")
        frame.pack(fill="x", padx=50, pady=3)
        tk.Label(frame, text=label_text, font=("Helvetica", 9), bg="white").pack(side="left")
        entry = tk.Entry(frame, font=("Helvetica", 10), bd=2, relief="groove")
        if def_val: entry.insert(0, def_val)
        entry.pack(side="right", expand=True, fill="x", padx=(10, 0))
        return entry

    # Input Data Atom
    e_z = create_input("Jumlah Proton (Z):")
    e_a = create_input("Nomor Massa (A):")
    e_mi = create_input("Massa Inti (sma):")
    
    # Massa standar proton dan neutron (sma)
    e_mp = create_input("Massa Proton (mp):", "1.0078")
    e_mn = create_input("Massa Neutron (mn):", "1.0086")

    def hitung():
        try:
            Z = float(e_z.get())
            A = float(e_a.get())
            mi = float(e_mi.get())
            mp = float(e_mp.get())
            mn = float(e_mn.get())
            
            # Jumlah neutron N = A - Z
            N = A - Z
            
            # Defek Massa delta_m = (Z*mp + N*mn) - mi
            dm = ((Z * mp) + (N * mn)) - mi
            
            # Energi Ikat E = dm * 931 MeV
            E = dm * 931
            
            res_txt = f"Defek Massa (Δm): {dm:.4f} sma\nEnergi Ikat Inti: {E:.2f} MeV"
            label_hasil.config(text=res_txt)
        except:
            messagebox.showerror("Error", "Input tidak valid!")

    tk.Button(container, text="HITUNG ENERGI IKAT", font=("Helvetica", 11, "bold"), 
              bg="#16a085", fg="white", pady=10, width=20, command=hitung, 
              relief="flat", cursor="hand2").pack(pady=20)
    
    label_hasil = tk.Label(container, text="Hasil akan muncul di sini", font=("Helvetica", 10), 
                           bg="#e8f8f5", fg="#16a085", padx=10, pady=10, width=40)
    label_hasil.pack()