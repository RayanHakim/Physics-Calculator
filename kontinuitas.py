import tkinter as tk
from tkinter import messagebox

def tampilkan_kontinuitas(container):
    for widget in container.winfo_children(): widget.destroy()
    container.configure(bg="white")
    tk.Label(container, text="PERSAMAAN KONTINUITAS (A1.v1 = A2.v2)", 
             font=("Helvetica", 14, "bold"), bg="white", fg="#1abc9c").pack(pady=20)
    
    def create_input(label_text):
        frame = tk.Frame(container, bg="white")
        frame.pack(fill="x", padx=50, pady=5)
        tk.Label(frame, text=label_text, font=("Helvetica", 10), bg="white").pack(side="left")
        entry = tk.Entry(frame, font=("Helvetica", 11), bd=2, relief="groove")
        entry.pack(side="right", expand=True, fill="x", padx=(10, 0))
        return entry

    e_a1 = create_input("Luas Penampang 1 (A1):")
    e_v1 = create_input("Kecepatan Aliran 1 (v1):")
    e_a2 = create_input("Luas Penampang 2 (A2):")

    def hitung():
        try:
            # v2 = (A1 * v1) / A2
            res = (float(e_a1.get()) * float(e_v1.get())) / float(e_a2.get())
            label_hasil.config(text=f"{res:.2f} m/s")
        except: messagebox.showerror("Error", "Input tidak valid!")

    tk.Button(container, text="HITUNG v2", font=("Helvetica", 11, "bold"), bg="#1abc9c", 
              fg="white", pady=10, width=20, command=hitung, relief="flat").pack(pady=20)
    
    label_hasil = tk.Label(container, text="0.00 m/s", font=("Helvetica", 24, "bold"), bg="white", fg="#2c3e50")
    label_hasil.pack()