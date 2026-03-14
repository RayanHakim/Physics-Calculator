import tkinter as tk
from tkinter import messagebox

def tampilkan_kinetik(container):
    for widget in container.winfo_children():
        widget.destroy()
    
    container.configure(bg="white")
    tk.Label(container, text="CALCULATE: ENERGI KINETIK", font=("Helvetica", 14, "bold"), 
             bg="white", fg="#e74c3c").pack(pady=20)

    # Styling input group
    def create_input(label_text):
        frame = tk.Frame(container, bg="white")
        frame.pack(fill="x", padx=50, pady=5)
        tk.Label(frame, text=label_text, font=("Helvetica", 10), bg="white").pack(side="left")
        entry = tk.Entry(frame, font=("Helvetica", 11), bd=2, relief="groove")
        entry.pack(side="right", expand=True, fill="x", padx=(10, 0))
        return entry

    entry_m = create_input("Massa (kg):")
    entry_v = create_input("Kecepatan (v):")

    def hitung():
        try:
            m = float(entry_m.get())
            v = float(entry_v.get())
            ek = 0.5 * m * (v**2)
            label_hasil.config(text=f"{ek:.2f} Joule")
            label_satuan.config(text="Energi Kinetik Terhitung")
        except ValueError:
            messagebox.showerror("Error", "Input harus berupa angka!")

    tk.Button(container, text="HITUNG SEKARANG", font=("Helvetica", 11, "bold"), 
              bg="#e74c3c", fg="white", pady=10, width=20, command=hitung, 
              relief="flat", cursor="hand2").pack(pady=30)

    label_satuan = tk.Label(container, text="Hasil Perhitungan:", font=("Helvetica", 9), bg="white", fg="#95a5a6")
    label_satuan.pack()
    label_hasil = tk.Label(container, text="0.00 Joule", font=("Helvetica", 24, "bold"), bg="white", fg="#2c3e50")
    label_hasil.pack()