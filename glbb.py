import tkinter as tk
from tkinter import messagebox

def tampilkan_glbb(container):
    for widget in container.winfo_children(): widget.destroy()
    container.configure(bg="white")
    tk.Label(container, text="CALCULATE: GLBB", font=("Helvetica", 14, "bold"), bg="white", fg="#2980b9").pack(pady=10)

    # Variabel pilihan rumus
    opsi = tk.IntVar(value=1)

    frame_opsi = tk.Frame(container, bg="white")
    frame_opsi.pack(pady=5)
    tk.Radiobutton(frame_opsi, text="Cari vt", variable=opsi, value=1, bg="white").grid(row=0, column=0)
    tk.Radiobutton(frame_opsi, text="Cari s", variable=opsi, value=2, bg="white").grid(row=0, column=1)
    tk.Radiobutton(frame_opsi, text="Cari vt²", variable=opsi, value=3, bg="white").grid(row=0, column=2)

    def create_input(label_text):
        frame = tk.Frame(container, bg="white")
        frame.pack(fill="x", padx=50, pady=2)
        tk.Label(frame, text=label_text, font=("Helvetica", 9), bg="white").pack(side="left")
        entry = tk.Entry(frame, font=("Helvetica", 10), bd=2, relief="groove")
        entry.pack(side="right", expand=True, fill="x", padx=(10, 0))
        return entry

    e_v0 = create_input("Kecepatan Awal (v0):")
    e_a = create_input("Percepatan (a):")
    e_t = create_input("Waktu (t):")
    e_s = create_input("Jarak (s) - Khusus rumus 3:")

    def hitung():
        try:
            v0 = float(e_v0.get())
            a = float(e_a.get())
            t = float(e_t.get()) if e_t.get() else 0
            s = float(e_s.get()) if e_s.get() else 0
            
            if opsi.get() == 1:
                res = v0 + (a * t)
                txt = f"{res:.2f} m/s"
            elif opsi.get() == 2:
                res = (v0 * t) + (0.5 * a * (t**2))
                txt = f"{res:.2f} m"
            else:
                res = (v0**2) + (2 * a * s)
                txt = f"{res:.2f} (m/s)²"
            
            label_hasil.config(text=txt)
        except: messagebox.showerror("Error", "Input data belum lengkap!")

    tk.Button(container, text="HITUNG GLBB", bg="#2980b9", fg="white", font=("Helvetica", 10, "bold"), 
              command=hitung, relief="flat", pady=10, width=20).pack(pady=20)
    label_hasil = tk.Label(container, text="0.00", font=("Helvetica", 20, "bold"), bg="white", fg="#2c3e50")
    label_hasil.pack()