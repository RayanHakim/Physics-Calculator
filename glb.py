import tkinter as tk
from tkinter import messagebox

def tampilkan_glb(container):
    for widget in container.winfo_children(): widget.destroy()
    container.configure(bg="white")
    tk.Label(container, text="CALCULATE: GLB (s = v . t)", 
             font=("Helvetica", 14, "bold"), bg="white", fg="#34495e").pack(pady=20)
    
    def create_input(label_text):
        frame = tk.Frame(container, bg="white")
        frame.pack(fill="x", padx=50, pady=5)
        tk.Label(frame, text=label_text, font=("Helvetica", 10), bg="white").pack(side="left")
        entry = tk.Entry(frame, font=("Helvetica", 11), bd=2, relief="groove")
        entry.pack(side="right", expand=True, fill="x", padx=(10, 0))
        return entry

    entry_v = create_input("Kecepatan (v):")
    entry_t = create_input("Waktu (t):")

    def hitung():
        try:
            res = float(entry_v.get()) * float(entry_t.get())
            label_hasil.config(text=f"{res:.2f} Meter")
        except: messagebox.showerror("Error", "Input tidak valid!")

    tk.Button(container, text="HITUNG JARAK", font=("Helvetica", 11, "bold"), 
              bg="#34495e", fg="white", pady=10, width=20, command=hitung, 
              relief="flat", cursor="hand2").pack(pady=20)

    label_hasil = tk.Label(container, text="0.00 m", font=("Helvetica", 24, "bold"), 
                           bg="white", fg="#2c3e50")
    label_hasil.pack()