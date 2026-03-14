import tkinter as tk
from tkinter import messagebox

def tampilkan_doppler(container):
    for widget in container.winfo_children(): widget.destroy()
    container.configure(bg="white")
    tk.Label(container, text="EFEK DOPPLER", font=("Helvetica", 14, "bold"), bg="white", fg="#34495e").pack(pady=10)

    def create_input(label_text, def_val=""):
        frame = tk.Frame(container, bg="white")
        frame.pack(fill="x", padx=50, pady=2)
        tk.Label(frame, text=label_text, font=("Helvetica", 9), bg="white").pack(side="left")
        entry = tk.Entry(frame, font=("Helvetica", 10), bd=2, relief="groove")
        if def_val: entry.insert(0, def_val)
        entry.pack(side="right", expand=True, fill="x", padx=(10, 0))
        return entry

    e_v = create_input("Cepat Rambat Bunyi (v):", "340")
    e_vp = create_input("Kecepatan Pendengar (vp):", "0")
    e_vs = create_input("Kecepatan Sumber (vs):", "0")
    e_fs = create_input("Frekuensi Sumber (fs):")

    tk.Label(container, text="*Gunakan tanda (-) jika menjauh/mendekat sesuai aturan fisika", 
             font=("Helvetica", 8, "italic"), bg="white", fg="red").pack()

    def hitung():
        try:
            v = float(e_v.get())
            vp = float(e_vp.get())
            vs = float(e_vs.get())
            fs = float(e_fs.get())
            
            res = ((v + vp) / (v + vs)) * fs
            label_hasil.config(text=f"{res:.2f} Hz")
        except: messagebox.showerror("Error", "Input tidak valid!")

    tk.Button(container, text="HITUNG FREKUENSI", font=("Helvetica", 11, "bold"), bg="#34495e", 
              fg="white", pady=10, width=20, command=hitung, relief="flat").pack(pady=20)
    
    label_hasil = tk.Label(container, text="0.00 Hz", font=("Helvetica", 24, "bold"), bg="white", fg="#2c3e50")
    label_hasil.pack()