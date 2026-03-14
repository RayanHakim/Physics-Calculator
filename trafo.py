import tkinter as tk
from tkinter import messagebox

def tampilkan_trafo(container):
    for widget in container.winfo_children(): widget.destroy()
    container.configure(bg="white")
    tk.Label(container, text="KALKULATOR TRANSFORMATOR", 
             font=("Helvetica", 14, "bold"), bg="white", fg="#f39c12").pack(pady=10)
    
    def create_input(label_text, def_val=""):
        frame = tk.Frame(container, bg="white")
        frame.pack(fill="x", padx=50, pady=5)
        tk.Label(frame, text=label_text, font=("Helvetica", 10), bg="white").pack(side="left")
        entry = tk.Entry(frame, font=("Helvetica", 11), bd=2, relief="groove")
        if def_val: entry.insert(0, def_val)
        entry.pack(side="right", expand=True, fill="x", padx=(10, 0))
        return entry

    e_vp = create_input("Tegangan Primer (Vp):")
    e_np = create_input("Lilitan Primer (Np):")
    e_ns = create_input("Lilitan Sekunder (Ns):")
    e_ip = create_input("Arus Primer (Ip) - Opsional:", "0")

    def hitung():
        try:
            vp = float(e_vp.get())
            np = float(e_np.get())
            ns = float(e_ns.get())
            ip = float(e_ip.get())
            
            # Rumus Vs = (Ns / Np) * Vp
            vs = (ns / np) * vp
            
            # Rumus Is = (Np / Ns) * Ip (Jika Ip diisi)
            is_val = (np / ns) * ip if ip > 0 else 0
            
            jenis = "STEP-UP" if vs > vp else "STEP-DOWN"
            
            res_txt = f"Tegangan Sekunder (Vs): {vs:.2f} V\nJenis: {jenis}"
            if is_val > 0:
                res_txt += f"\nArus Sekunder (Is): {is_val:.2f} A"
                
            label_hasil.config(text=res_txt)
        except ZeroDivisionError:
            messagebox.showerror("Error", "Lilitan tidak boleh nol!")
        except:
            messagebox.showerror("Error", "Input tidak valid!")

    tk.Button(container, text="HITUNG TRAFO", font=("Helvetica", 11, "bold"), 
              bg="#f39c12", fg="white", pady=10, width=20, command=hitung, 
              relief="flat", cursor="hand2").pack(pady=20)
    
    label_hasil = tk.Label(container, text="Hasil akan muncul di sini", font=("Helvetica", 10), 
                           bg="#fdf2e9", fg="#2c3e50", padx=10, pady=10, width=40)
    label_hasil.pack()