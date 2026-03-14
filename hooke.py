import tkinter as tk
from tkinter import messagebox

def tampilkan_hooke(container):
    for widget in container.winfo_children(): widget.destroy()
    container.configure(bg="white")
    tk.Label(container, text="HUKUM HOOKE (PEGAS)", 
             font=("Helvetica", 14, "bold"), bg="white", fg="#d35400").pack(pady=20)

    def create_input(label_text):
        frame = tk.Frame(container, bg="white")
        frame.pack(fill="x", padx=50, pady=5)
        tk.Label(frame, text=label_text, font=("Helvetica", 10), bg="white").pack(side="left")
        entry = tk.Entry(frame, font=("Helvetica", 11), bd=2, relief="groove")
        entry.pack(side="right", expand=True, fill="x", padx=(10, 0))
        return entry

    e_k = create_input("Konstanta Pegas (k):")
    e_dx = create_input("Perubahan Panjang (Δx):")

    def hitung():
        try:
            f = float(e_k.get()) * float(e_dx.get())
            label_hasil.config(text=f"{f:.2f} Newton")
        except: messagebox.showerror("Error", "Input tidak valid!")

    tk.Button(container, text="HITUNG GAYA PEGAS", font=("Helvetica", 11, "bold"), 
              bg="#d35400", fg="white", pady=10, width=20, command=hitung, 
              relief="flat").pack(pady=20)
    
    label_hasil = tk.Label(container, text="0.00 N", font=("Helvetica", 24, "bold"), bg="white", fg="#2c3e50")
    label_hasil.pack()