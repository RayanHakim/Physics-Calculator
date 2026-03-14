import tkinter as tk
from tkinter import messagebox

def tampilkan_lensa(container):
    for widget in container.winfo_children(): widget.destroy()
    container.configure(bg="white")
    tk.Label(container, text="KALKULATOR LENSA", 
             font=("Helvetica", 14, "bold"), bg="white", fg="#1abc9c").pack(pady=10)
    
    # Variabel Pilihan Lensa
    jenis_lensa = tk.StringVar(value="cembung")

    frame_opsi = tk.Frame(container, bg="white")
    frame_opsi.pack(pady=5)
    tk.Radiobutton(frame_opsi, text="Lensa Cembung (+)", variable=jenis_lensa, 
                   value="cembung", bg="white").grid(row=0, column=0, padx=10)
    tk.Radiobutton(frame_opsi, text="Lensa Cekung (-)", variable=jenis_lensa, 
                   value="cekung", bg="white").grid(row=0, column=1, padx=10)

    def create_input(label_text):
        frame = tk.Frame(container, bg="white")
        frame.pack(fill="x", padx=50, pady=5)
        tk.Label(frame, text=label_text, font=("Helvetica", 10), bg="white").pack(side="left")
        entry = tk.Entry(frame, font=("Helvetica", 11), bd=2, relief="groove")
        entry.pack(side="right", expand=True, fill="x", padx=(10, 0))
        return entry

    e_f = create_input("Titik Fokus (f):")
    e_s = create_input("Jarak Benda (s):")

    def hitung():
        try:
            f_val = float(e_f.get())
            s_val = float(e_s.get())
            
            # Jika lensa cekung, fokus harus jadi negatif dalam perhitungan
            f = f_val if jenis_lensa.get() == "cembung" else -f_val
            
            # Rumus: 1/s' = 1/f - 1/s
            if f == s_val:
                label_hasil.config(text="Bayangan di Tak Hingga")
                return

            s_aksen = 1 / ((1/f) - (1/s_val))
            perbesaran = abs(s_aksen / s_val)
            
            sifat = "Nyata, Terbalik" if s_aksen > 0 else "Maya, Tegak"
            ukuran = "Diperbesar" if perbesaran > 1 else "Diperkecil"

            label_hasil.config(text=f"s' = {s_aksen:.2f} cm")
            label_info.config(text=f"Sifat: {sifat}, {ukuran} (M={perbesaran:.2f}x)")
                
        except:
            messagebox.showerror("Error", "Input tidak valid!")

    tk.Button(container, text="HITUNG BAYANGAN", font=("Helvetica", 11, "bold"), 
              bg="#1abc9c", fg="white", pady=10, width=20, command=hitung, 
              relief="flat", cursor="hand2").pack(pady=20)
    
    label_info = tk.Label(container, text="Sifat Bayangan:", font=("Helvetica", 9), bg="white", fg="#7f8c8d")
    label_info.pack()
    label_hasil = tk.Label(container, text="0.00 cm", font=("Helvetica", 24, "bold"), bg="white", fg="#2c3e50")
    label_hasil.pack()