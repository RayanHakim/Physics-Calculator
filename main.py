import tkinter as tk
from tkinter import ttk

# --- 1. IMPORT SEMUA MODUL RUMUS ---
# Mekanika
from kinematika import tampilkan_kinematika
from glb import tampilkan_glb
from glbb import tampilkan_glbb
from gaya import tampilkan_gaya
from usaha import tampilkan_usaha
from katrol import tampilkan_katrol
from gerak_vertikal import tampilkan_gerak_vertikal
from rotasi import tampilkan_rotasi
from momentum import tampilkan_momentum
from hooke import tampilkan_hooke

# Fluida
from massa_jenis import tampilkan_massa_jenis
from hidrostatis import tampilkan_hidrostatis
from archimedes import tampilkan_archimedes
from kontinuitas import tampilkan_kontinuitas

# Energi & Kalor
from kinetik import tampilkan_kinetik
from potensial import tampilkan_potensial
from mekanik import tampilkan_mekanik
from suhu import tampilkan_suhu
from kalor import tampilkan_kalor
from kalor_laten import tampilkan_kalor_laten

# Listrik & Magnet
from ohm import tampilkan_ohm
from rangkaian import tampilkan_rangkaian
from coulomb import tampilkan_coulomb
from induksi import tampilkan_induksi
from trafo import tampilkan_trafo

# Optik & Gelombang
from lensa import tampilkan_lensa
from gelombang import tampilkan_gelombang
from doppler import tampilkan_doppler

# Fisika Modern
from nuklir import tampilkan_nuklir
from gravitasi import tampilkan_gravitasi
from relativitas import tampilkan_relativitas
from atom import tampilkan_atom

class AppFisikaSuper:
    def __init__(self, root):
        self.root = root
        self.root.title("Physics Calculator")
        self.root.geometry("1100x850")
        self.root.configure(bg="#f0f3f5")

        # --- HEADER ---
        header = tk.Frame(root, bg="#2c3e50", height=100)
        header.pack(fill="x")
        tk.Label(header, text="🚀 PHYSICS CALCULATOR ", font=("Helvetica", 24, "bold"), 
                 fg="white", bg="#2c3e50", pady=20).pack()

        # --- CONTAINER UTAMA (SIDEBAR + CONTENT) ---
        main_container = tk.Frame(root, bg="#f0f3f5")
        main_container.pack(fill="both", expand=True)

        # --- SIDEBAR NAVIGASI (Scrollable) ---
        sidebar_canvas = tk.Canvas(main_container, bg="#f0f3f5", width=250, highlightthickness=0)
        scrollbar = ttk.Scrollbar(main_container, orient="vertical", command=sidebar_canvas.yview)
        self.nav_frame = tk.Frame(sidebar_canvas, bg="#f0f3f5")

        self.nav_frame.bind(
            "<Configure>",
            lambda e: sidebar_canvas.configure(scrollregion=sidebar_canvas.bbox("all"))
        )

        sidebar_canvas.create_window((0, 0), window=self.nav_frame, anchor="nw")
        sidebar_canvas.configure(yscrollcommand=scrollbar.set)

        sidebar_canvas.pack(side="left", fill="y", padx=10, pady=10)
        scrollbar.pack(side="left", fill="y")

        # --- CONTENT FRAME ---
        self.content_frame = tk.Frame(main_container, bg="white", bd=0)
        self.content_frame.pack(side="right", fill="both", expand=True, padx=20, pady=20)
        
        self.welcome_msg = tk.Label(self.content_frame, 
                                     text="Halo Rayan!\nPilih kategori di sebelah kiri untuk mulai menghitung.", 
                                     font=("Helvetica", 12), bg="white", fg="#95a5a6")
        self.welcome_msg.place(relx=0.5, rely=0.5, anchor="center")

        # --- TOMBOL-TOMBOL NAVIGASI ---
        self.btn_style = {"font": ("Helvetica", 9), "width": 22, "height": 1, "fg": "white", "relief": "flat", "cursor": "hand2"}
        self.build_menu()

    def build_menu(self):
        # KATEGORI MEKANIKA
        cat_mekanika = self.create_category("🛠️ MEKANIKA", "#e74c3c")
        self.add_btn(cat_mekanika, "Vektor & Kecepatan", "#e74c3c", tampilkan_kinematika)
        self.add_btn(cat_mekanika, "GLB (Jarak)", "#e74c3c", tampilkan_glb)
        self.add_btn(cat_mekanika, "GLBB", "#e74c3c", tampilkan_glbb)
        self.add_btn(cat_mekanika, "Gaya (F=ma)", "#e74c3c", tampilkan_gaya)
        self.add_btn(cat_mekanika, "Usaha (W)", "#e74c3c", tampilkan_usaha)
        self.add_btn(cat_mekanika, "Gerak Vertikal", "#e74c3c", tampilkan_gerak_vertikal)
        self.add_btn(cat_mekanika, "Katrol", "#e74c3c", tampilkan_katrol)
        self.add_btn(cat_mekanika, "Rotasi & Torsi", "#e74c3c", tampilkan_rotasi)
        self.add_btn(cat_mekanika, "Momentum", "#e74c3c", tampilkan_momentum)
        self.add_btn(cat_mekanika, "Hukum Hooke", "#e74c3c", tampilkan_hooke)

        # KATEGORI ENERGI & KALOR
        cat_energi = self.create_category("🔥 ENERGI & KALOR", "#f39c12")
        self.add_btn(cat_energi, "Energi Kinetik", "#f39c12", tampilkan_kinetik)
        self.add_btn(cat_energi, "Energi Potensial", "#f39c12", tampilkan_potensial)
        self.add_btn(cat_energi, "Energi Mekanik", "#f39c12", tampilkan_mekanik)
        self.add_btn(cat_energi, "Konversi Suhu", "#f39c12", tampilkan_suhu)
        self.add_btn(cat_energi, "Kalor (Q=mcΔT)", "#f39c12", tampilkan_kalor)
        self.add_btn(cat_energi, "Kalor Laten", "#f39c12", tampilkan_kalor_laten)

        # KATEGORI FLUIDA
        cat_fluida = self.create_category("💧 FLUIDA", "#1abc9c")
        self.add_btn(cat_fluida, "Massa Jenis", "#1abc9c", tampilkan_massa_jenis)
        self.add_btn(cat_fluida, "Hidrostatis", "#1abc9c", tampilkan_hidrostatis)
        self.add_btn(cat_fluida, "Archimedes", "#1abc9c", tampilkan_archimedes)
        self.add_btn(cat_fluida, "Kontinuitas", "#1abc9c", tampilkan_kontinuitas)

        # KATEGORI LISTRIK & MAGNET
        cat_listrik = self.create_category("⚡ LISTRIK & MAGNET", "#8e44ad")
        self.add_btn(cat_listrik, "Hukum Ohm", "#8e44ad", tampilkan_ohm)
        self.add_btn(cat_listrik, "Rangkaian R", "#8e44ad", tampilkan_rangkaian)
        self.add_btn(cat_listrik, "Gaya Coulomb", "#8e44ad", tampilkan_coulomb)
        self.add_btn(cat_listrik, "Induksi Magnet", "#8e44ad", tampilkan_induksi)
        self.add_btn(cat_listrik, "Transformator", "#8e44ad", tampilkan_trafo)

        # KATEGORI OPTIK & GELOMBANG
        cat_optik = self.create_category("🌊 OPTIK & GELOMBANG", "#3498db")
        self.add_btn(cat_optik, "Lensa Cekung/Cembung", "#3498db", tampilkan_lensa)
        self.add_btn(cat_optik, "Cepat Rambat", "#3498db", tampilkan_gelombang)
        self.add_btn(cat_optik, "Efek Doppler", "#3498db", tampilkan_doppler)

        # KATEGORI FISIKA MODERN
        cat_modern = self.create_category("⚛️ FISIKA MODERN", "#2c3e50")
        self.add_btn(cat_modern, "Gravitasi Planet", "#2c3e50", tampilkan_gravitasi)
        self.add_btn(cat_modern, "Fusi & Fisi", "#2c3e50", tampilkan_nuklir)
        self.add_btn(cat_modern, "Relativitas", "#2c3e50", tampilkan_relativitas)
        self.add_btn(cat_modern, "Struktur Atom", "#2c3e50", tampilkan_atom)

    def create_category(self, title, color):
        lbl = tk.Label(self.nav_frame, text=title, font=("Helvetica", 10, "bold"), 
                       bg="#f0f3f5", fg=color, pady=10)
        lbl.pack(fill="x")
        frame = tk.Frame(self.nav_frame, bg="#f0f3f5")
        frame.pack(fill="x", padx=10)
        return frame

    def add_btn(self, parent, text, color, cmd):
        btn = tk.Button(parent, text=text, bg=color, **self.btn_style, 
                        command=lambda: cmd(self.content_frame))
        btn.pack(pady=2)

if __name__ == "__main__":
    root = tk.Tk()
    app = AppFisikaSuper(root)
    root.mainloop()