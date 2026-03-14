import tkinter as tk
from tkinter import messagebox

def tampilkan_gravitasi(container):
    for widget in container.winfo_children(): widget.destroy()
    container.configure(bg="white")
    tk.Label(container, text="HUKUM GRAVITASI NEWTON", 
             font=("Helvetica", 14, "bold"), bg="white", fg="#2c3e50").pack(pady=20)
    
    tk.Label(container, text="Rumus: F = G * (m1 * m2) / r²", 
             font=("Helvetica", 9, "italic"), bg="white", fg="#7f8c8d").pack()

    def create_input(label_text, def_val=""):
        frame = tk.Frame(container, bg="white")
        frame.pack(fill="x", padx=50, pady=5)
        tk.Label(frame, text=label_text, font=("Helvetica", 10), bg="white").pack(side="left")
        entry = tk.Entry(frame, font=("Helvetica", 11), bd=2, relief="groove")
        if def_val: entry.insert(0, def_val)
        entry.pack(side="right", expand=True, fill="x", padx=(10, 0))
        return entry

    # G adalah konstanta tetap
    e_g = create_input("Konstanta G (6.67e-11):", "6.67e-11")
    e_m1 = create_input("Massa Benda 1 (kg):")
    e_m2 = create_input("Massa Benda 2 (kg):")
    e_r = create_input("Jarak Antar Pusat (m):")

    def hitung():
        try:
            G = float(e_g.get())
            m1 = float(e_m1.get())
            m2 = float(e_m2.get())
            r = float(e_r.get())
            
            # Rumus Gravitasi
            f_gravitasi = G * (m1 * m2) / (r**2)
            
            label_hasil.config(text=f"{f_gravitasi:.2e} Newton")
            label_info.config(text="Gaya Tarik-Menarik Terhitung", fg="#2c3e50")
                
        except ZeroDivisionError:
            messagebox.showerror("Error", "Jarak (r) tidak boleh nol!")
        except:
            messagebox.showerror("Error", "Input tidak valid! Gunakan format scientific (ex: 6e24)")

    tk.Button(container, text="HITUNG GAYA GRAVITASI", font=("Helvetica", 11, "bold"), 
              bg="#2c3e50", fg="#f1c40f", pady=10, width=25, command=hitung, 
              relief="flat", cursor="hand2").pack(pady=20)
    
    label_info = tk.Label(container, text="Hasil Perhitungan:", font=("Helvetica", 9), bg="white")
    label_info.pack()
    label_hasil = tk.Label(container, text="0.00 N", font=("Helvetica", 24, "bold"), bg="white", fg="#c0392b")
    label_hasil.pack()