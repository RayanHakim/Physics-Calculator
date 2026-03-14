import tkinter as tk
from tkinter import messagebox

def tampilkan_suhu(container):
    for widget in container.winfo_children():
        widget.destroy()
    
    container.configure(bg="white")
    tk.Label(container, text="CONVERTER: SUHU", font=("Helvetica", 14, "bold"), 
             bg="white", fg="#3498db").pack(pady=20)

    # Frame untuk Input Nilai
    frame_input = tk.Frame(container, bg="white")
    frame_input.pack(fill="x", padx=50, pady=5)
    tk.Label(frame_input, text="Nilai Suhu:", font=("Helvetica", 10), bg="white").pack(side="left")
    entry_suhu = tk.Entry(frame_input, font=("Helvetica", 11), bd=2, relief="groove")
    entry_suhu.pack(side="right", expand=True, fill="x", padx=(10, 0))

    # Frame untuk Dropdown Pilihan
    frame_pilihan = tk.Frame(container, bg="white")
    frame_pilihan.pack(pady=20)

    # Satuan Asal
    unit_asal = tk.StringVar(container)
    unit_asal.set("Celcius")
    opt_asal = tk.OptionMenu(frame_pilihan, unit_asal, "Celcius", "Reamur", "Fahrenheit")
    opt_asal.config(font=("Helvetica", 10), bg="#ecf0f1", relief="flat")
    opt_asal.grid(row=0, column=0, padx=10)

    tk.Label(frame_pilihan, text="➔", font=("Helvetica", 12, "bold"), bg="white", fg="#7f8c8d").grid(row=0, column=1)

    # Satuan Tujuan
    unit_tujuan = tk.StringVar(container)
    unit_tujuan.set("Fahrenheit")
    opt_tujuan = tk.OptionMenu(frame_pilihan, unit_tujuan, "Celcius", "Reamur", "Fahrenheit")
    opt_tujuan.config(font=("Helvetica", 10), bg="#ecf0f1", relief="flat")
    opt_tujuan.grid(row=0, column=2, padx=10)

    def hitung():
        try:
            nilai = float(entry_suhu.get())
            asal = unit_asal.get()
            tujuan = unit_tujuan.get()
            hasil = 0

            # Logika Konversi ke Celcius dulu sebagai perantara
            if asal == "Celcius": c = nilai
            elif asal == "Reamur": c = nilai / 0.8
            elif asal == "Fahrenheit": c = (nilai - 32) * 5/9

            # Dari Celcius ke Tujuan
            if tujuan == "Celcius": hasil = c
            elif tujuan == "Reamur": hasil = c * 0.8
            elif tujuan == "Fahrenheit": hasil = (c * 9/5) + 32

            label_hasil.config(text=f"{hasil:.2f} °{tujuan[0]}")
            label_info.config(text=f"Konversi dari {asal} ke {tujuan}")
        except ValueError:
            messagebox.showerror("Error", "Input harus berupa angka!")

    tk.Button(container, text="KONVERSI SEKARANG", font=("Helvetica", 11, "bold"), 
              bg="#3498db", fg="white", pady=10, width=20, command=hitung, 
              relief="flat", cursor="hand2").pack(pady=20)

    label_info = tk.Label(container, text="Hasil Konversi:", font=("Helvetica", 9), bg="white", fg="#95a5a6")
    label_info.pack()
    label_hasil = tk.Label(container, text="0.00 °", font=("Helvetica", 24, "bold"), bg="white", fg="#2c3e50")
    label_hasil.pack()