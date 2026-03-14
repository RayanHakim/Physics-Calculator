import tkinter as tk
from tkinter import messagebox

def tampilkan_mekanik(container):
    for widget in container.winfo_children():
        widget.destroy()
    
    container.configure(bg="white")
    tk.Label(container, text="CALCULATE: ENERGI MEKANIK", font=("Helvetica", 14, "bold"), 
             bg="white", fg="#27ae60").pack(pady=20)

    def create_input(label_text):
        frame = tk.Frame(container, bg="white")
        frame.pack(fill="x", padx=50, pady=5)
        tk.Label(frame, text=label_text, font=("Helvetica", 10), bg="white").pack(side="left")
        entry = tk.Entry(frame, font=("Helvetica", 11), bd=2, relief="groove")
        entry.pack(side="right", expand=True, fill="x", padx=(10, 0))
        return entry

    entry_ek = create_input("Energi Kinetik (Ek):")
    entry_ep = create_input("Energi Potensial (Ep):")

    def hitung():
        try:
            ek = float(entry_ek.get())
            ep = float(entry_ep.get())
            em = ek + ep
            label_hasil.config(text=f"{em:.2f} Joule")
            label_info.config(text="Energi Mekanik Total")
        except ValueError:
            messagebox.showerror("Error", "Input harus berupa angka!")

    tk.Button(container, text="HITUNG SEKARANG", font=("Helvetica", 11, "bold"), 
              bg="#2ecc71", fg="white", pady=10, width=20, command=hitung, 
              relief="flat", cursor="hand2").pack(pady=30)

    label_info = tk.Label(container, text="Hasil Perhitungan:", font=("Helvetica", 9), bg="white", fg="#95a5a6")
    label_info.pack()
    label_hasil = tk.Label(container, text="0.00 Joule", font=("Helvetica", 24, "bold"), bg="white", fg="#2c3e50")
    label_hasil.pack()