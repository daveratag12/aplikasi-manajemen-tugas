
import tkinter as tk
from tkinter import messagebox

from config.database import connect_database
from ui.tasks import buka_tasks
from ui.courses import buka_courses


BG = "#111827"
SIDEBAR = "#1F2937"
CARD = "#273449"
ACCENT = "#3B82F6"
ACCENT_HOVER = "#2563EB"
WHITE = "#F9FAFB"
MUTED = "#9CA3AF"
GREEN = "#22C55E"
ORANGE = "#F59E0B"
RED = "#EF4444"


def buka_dashboard(nama, user_id):

    root = tk.Tk()
    root.title("Student Task Management")
    root.geometry("1100x700")
    root.resizable(False, False)
    root.configure(bg=BG)

    def hitung_data():

        connection = connect_database()

        if connection is None:
            messagebox.showerror(
                "Error",
                "Koneksi database gagal!",
                parent=root
            )
            return None

        cursor = None

        try:
            cursor = connection.cursor()

            cursor.execute(
                """
                SELECT
                    COUNT(*),
                    SUM(CASE
                        WHEN status = 'Belum Selesai'
                        THEN 1 ELSE 0
                    END),
                    SUM(CASE
                        WHEN status = 'Selesai'
                        THEN 1 ELSE 0
                    END)
                FROM tasks
                WHERE user_id = %s
                """,
                (user_id,)
            )

            hasil = cursor.fetchone()

            total = hasil[0] or 0
            belum = hasil[1] or 0
            selesai = hasil[2] or 0

            cursor.execute(
                """
                SELECT COUNT(*)
                FROM courses
                WHERE user_id = %s
                """,
                (user_id,)
            )

            matkul = cursor.fetchone()[0] or 0

            return total, belum, selesai, matkul

        except Exception as e:
            print("Terjadi kesalahan dashboard", e)
            
            messagebox.showerror(
                "Error",
                "Gagal mengambil data dashboard",
                parent=root
            )
            return None

        finally:
            if cursor:
                cursor.close()

            connection.close()

    main_frame = tk.Frame(root, bg=BG)
    main_frame.pack(fill="both", expand=True)

    sidebar = tk.Frame(
        main_frame,
        bg=SIDEBAR,
        width=230
    )
    sidebar.pack(side="left", fill="y")
    sidebar.pack_propagate(False)

    tk.Label(
        sidebar,
        text="STUDENT",
        font=("Arial", 19, "bold"),
        fg=WHITE,
        bg=SIDEBAR
    ).pack(anchor="w", padx=22, pady=(30, 0))

    tk.Label(
        sidebar,
        text="TASK MANAGEMENT",
        font=("Arial", 10),
        fg=MUTED,
        bg=SIDEBAR
    ).pack(anchor="w", padx=22, pady=(0, 35))

    tk.Label(
        sidebar,
        text="MENU UTAMA",
        font=("Arial", 9, "bold"),
        fg=MUTED,
        bg=SIDEBAR
    ).pack(anchor="w", padx=22, pady=(0, 12))

    content_frame = tk.Frame(
        main_frame,
        bg=BG
    )
    content_frame.pack(
        side="right",
        fill="both",
        expand=True
    )

 
    def bersihkan_konten():

        for widget in content_frame.winfo_children():
            widget.destroy()

 
    def buat_tombol_menu(teks, perintah, warna=SIDEBAR):

        return tk.Button(
            sidebar,
            text=teks,
            command=perintah,
            font=("Arial", 10, "bold"),
            fg=WHITE,
            bg=warna,
            activebackground=ACCENT_HOVER,
            activeforeground=WHITE,
            relief="flat",
            bd=0,
            anchor="w",
            padx=22,
            height=2,
            cursor="hand2"
        )

  
    def tampilkan_dashboard():

        bersihkan_konten()


        header = tk.Frame(
            content_frame,
            bg=BG
        )
        header.pack(
            fill="x",
            padx=35,
            pady=(30, 10)
        )

        tk.Label(
            header,
            text="Dashboard Mahasiswa",
            font=("Arial", 22, "bold"),
            fg=WHITE,
            bg=BG
        ).pack(anchor="w")

        tk.Label(
            header,
            text=f"Selamat datang, {nama}!",
            font=("Arial", 11),
            fg=MUTED,
            bg=BG
        ).pack(anchor="w", pady=7)

        
        welcome = tk.Frame(
            content_frame,
            bg=SIDEBAR
        )
        welcome.pack(
            fill="x",
            padx=35,
            pady=15
        )

        tk.Label(
            welcome,
            text="Kelola tugas dan mata kuliahmu dengan lebih mudah.",
            font=("Arial", 11),
            fg=WHITE,
            bg=SIDEBAR
        ).pack(
            anchor="w",
            padx=20,
            pady=20
        )

        
        tk.Label(
            content_frame,
            text="Ringkasan Aktivitas",
            font=("Arial", 15, "bold"),
            fg=WHITE,
            bg=BG
        ).pack(
            anchor="w",
            padx=35,
            pady=(20, 5)
        )

        frame_cards = tk.Frame(
            content_frame,
            bg=BG
        )
        frame_cards.pack(
            fill="x",
            padx=30,
            pady=15
        )

        def buat_kartu(judul, warna):

            card = tk.Frame(
                frame_cards,
                bg=CARD,
                width=175,
                height=115
            )

            card.pack(
                side="left",
                padx=5,
                expand=True,
                fill="both"
            )

            card.pack_propagate(False)

            tk.Label(
                card,
                text=judul,
                font=("Arial", 9),
                fg=MUTED,
                bg=CARD
            ).pack(
                anchor="w",
                padx=12,
                pady=(15, 5)
            )

            angka = tk.Label(
                card,
                text="0",
                font=("Arial", 24, "bold"),
                fg=warna,
                bg=CARD
            )

            angka.pack(
                anchor="w",
                padx=12
            )

            return angka

        label_total = buat_kartu("Total Tugas", ACCENT)
        label_belum = buat_kartu("Belum Selesai", ORANGE)
        label_selesai = buat_kartu("Selesai", GREEN)
        label_matkul = buat_kartu("Mata Kuliah", WHITE)

        def perbarui_dashboard():

            data = hitung_data()

            if data is None:
                return

            total, belum, selesai, matkul = data

            label_total.config(text=str(total))
            label_belum.config(text=str(belum))
            label_selesai.config(text=str(selesai))
            label_matkul.config(text=str(matkul))

        tk.Button(
            content_frame,
            text="Refresh Dashboard",
            command=perbarui_dashboard,
            font=("Arial", 10, "bold"),
            fg=WHITE,
            bg=SIDEBAR,
            activebackground=ACCENT_HOVER,
            activeforeground=WHITE,
            relief="flat",
            bd=0,
            width=20,
            height=2,
            cursor="hand2"
        ).pack(
            anchor="w",
            padx=35,
            pady=20
        )

        perbarui_dashboard()


    def tampilkan_tugas():

        bersihkan_konten()

        buka_tasks(content_frame, user_id)


    def tampilkan_matkul():

        bersihkan_konten()

        buka_courses(content_frame, user_id)


    buat_tombol_menu(
        "Dashboard",
        tampilkan_dashboard
    ).pack(fill="x", padx=10, pady=3)

    buat_tombol_menu(
        "Kelola Tugas",
        tampilkan_tugas
    ).pack(fill="x", padx=10, pady=3)

    buat_tombol_menu(
        "Kelola Mata Kuliah",
        tampilkan_matkul
    ).pack(fill="x", padx=10, pady=3)


    tk.Label(
        sidebar,
        text=f"Pengguna: {nama}",
        font=("Arial", 9),
        fg=MUTED,
        bg=SIDEBAR,
        wraplength=180
    ).pack(
        side="bottom",
        anchor="w",
        padx=22,
        pady=20
    )


    def logout():

        konfirmasi = messagebox.askyesno(
            "Konfirmasi Logout",
            "Yakin ingin keluar dari aplikasi?",
            parent=root
        )

        if konfirmasi:
            root.destroy()

    tk.Button(
        sidebar,
        text="Logout",
        command=logout,
        font=("Arial", 10, "bold"),
        fg=WHITE,
        bg=RED,
        activebackground="#DC2626",
        activeforeground=WHITE,
        relief="flat",
        bd=0,
        width=17,
        height=2,
        cursor="hand2"
    ).pack(
        side="bottom",
        padx=15,
        pady=10,
        fill="x"
    )

    tampilkan_dashboard()

    root.mainloop()


if __name__ == "__main__":
    buka_dashboard("Mahasiswa", 1)
