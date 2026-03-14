import tkinter as tk
from tkinter import messagebox

def tampilkan_rangkaian(container):
    for widget in container.winfo_children():
        widget.destroy()
    
    container.configure(bg="white")
    tk.Label(container, text="CALCULATE: RANGKAIAN HAMBATAN (R)", font=("Helvetica", 14, "bold"), 
             bg="white", fg="#8e44ad").pack(pady=10)

    # Info Cara Input
    tk.Label(container, text="Masukkan nilai hambatan dipisahkan koma\nContoh: 10, 20, 30", 
             font=("Helvetica", 9, "italic"), bg="white", fg="#7f8c8d").pack(pady=5)

    # Input Field
    frame_input = tk.Frame(container, bg="white")
    frame_input.pack(fill="x", padx=50, pady=10)
    tk.Label(frame_input, text="Nilai R:", font=("Helvetica", 10), bg="white").pack(side="left")
    entry_r = tk.Entry(frame_input, font=("Helvetica", 11), bd=2, relief="groove")
    entry_r.pack(side="right", expand=True, fill="x", padx=(10, 0))

    def hitung_seri():
        try:
            # Mengambil data, pecah berdasarkan koma, ubah ke float
            data = [float(x.strip()) for x in entry_r.get().split(",")]
            hasil = sum(data)
            label_hasil.config(text=f"{hasil:.2f} Ω")
            label_info.config(text=f"Total Hambatan Seri ({len(data)} Resistor)")
        except:
            messagebox.showerror("Error", "Format input salah! Gunakan angka dipisahkan koma.")

    def hitung_paralel():
        try:
            data = [float(x.strip()) for x in entry_r.get().split(",")]
            # Rumus: 1/Rtotal = 1/R1 + 1/R2 + ...
            seper_total = sum(1/x for x in data)
            hasil = 1 / seper_total
            label_hasil.config(text=f"{hasil:.2f} Ω")
            label_info.config(text=f"Total Hambatan Paralel ({len(data)} Resistor)")
        except ZeroDivisionError:
            messagebox.showerror("Error", "Hambatan tidak boleh 0!")
        except:
            messagebox.showerror("Error", "Format input salah! Gunakan angka dipisahkan koma.")

    # Tombol Aksi
    frame_btn = tk.Frame(container, bg="white")
    frame_btn.pack(pady=20)

    tk.Button(frame_btn, text="HITUNG SERI", font=("Helvetica", 10, "bold"), 
              bg="#8e44ad", fg="white", width=15, pady=8, command=hitung_seri, 
              relief="flat", cursor="hand2").grid(row=0, column=0, padx=10)

    tk.Button(frame_btn, text="HITUNG PARALEL", font=("Helvetica", 10, "bold"), 
              bg="#9b59b6", fg="white", width=15, pady=8, command=hitung_paralel, 
              relief="flat", cursor="hand2").grid(row=0, column=1, padx=10)

    # Display Hasil
    label_info = tk.Label(container, text="Hasil Perhitungan:", font=("Helvetica", 9), bg="white", fg="#95a5a6")
    label_info.pack(pady=(10, 0))
    label_hasil = tk.Label(container, text="0.00 Ω", font=("Helvetica", 24, "bold"), bg="white", fg="#2c3e50")
    label_hasil.pack()