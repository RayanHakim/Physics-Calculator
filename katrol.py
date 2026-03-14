import tkinter as tk
from tkinter import messagebox

def tampilkan_katrol(container):
    for widget in container.winfo_children(): widget.destroy()
    container.configure(bg="white")
    tk.Label(container, text="KALKULATOR KATROL", 
             font=("Helvetica", 14, "bold"), bg="white", fg="#7f8c8d").pack(pady=10)
    
    # Pilihan Jenis Katrol
    jenis = tk.StringVar(value="tetap")
    frame_opsi = tk.Frame(container, bg="white")
    frame_opsi.pack(pady=5)
    tk.Radiobutton(frame_opsi, text="Tetap (KM=1)", variable=jenis, value="tetap", bg="white").grid(row=0, column=0, padx=5)
    tk.Radiobutton(frame_opsi, text="Bebas (KM=2)", variable=jenis, value="bebas", bg="white").grid(row=0, column=1, padx=5)
    tk.Radiobutton(frame_opsi, text="Majemuk", variable=jenis, value="majemuk", bg="white").grid(row=0, column=2, padx=5)

    def create_input(label_text, def_val=""):
        frame = tk.Frame(container, bg="white")
        frame.pack(fill="x", padx=50, pady=5)
        tk.Label(frame, text=label_text, font=("Helvetica", 10), bg="white").pack(side="left")
        entry = tk.Entry(frame, font=("Helvetica", 11), bd=2, relief="groove")
        if def_val: entry.insert(0, def_val)
        entry.pack(side="right", expand=True, fill="x", padx=(10, 0))
        return entry

    e_w = create_input("Berat Beban (W) - Newton:")
    e_n = create_input("Jumlah Tali/Katrol (Khusus Majemuk):", "1")

    def hitung():
        try:
            w = float(e_w.get())
            mode = jenis.get()
            
            if mode == "tetap":
                f = w
                km = 1
            elif mode == "bebas":
                f = w / 2
                km = 2
            else:
                n = float(e_n.get())
                f = w / n
                km = n
            
            label_hasil.config(text=f"Gaya Kuasa (F): {f:.2f} N")
            label_info.config(text=f"Keuntungan Mekanis (KM): {km}")
        except:
            messagebox.showerror("Error", "Input tidak valid!")

    tk.Button(container, text="HITUNG GAYA", font=("Helvetica", 11, "bold"), 
              bg="#7f8c8d", fg="white", pady=10, width=20, command=hitung, 
              relief="flat", cursor="hand2").pack(pady=20)
    
    label_info = tk.Label(container, text="Hasil Analisis:", font=("Helvetica", 9), bg="white", fg="#7f8c8d")
    label_info.pack()
    label_hasil = tk.Label(container, text="0.00 N", font=("Helvetica", 24, "bold"), bg="white", fg="#2c3e50")
    label_hasil.pack()