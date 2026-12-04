
import tkinter as tk
from tkinter import messagebox
from config.database import connect_database


BG = "#111827"
CARD = "#1F2937"
INPUT = "#374151"
ACCENT = "#3B82F6"
ACCENT_HOVER = "#2563EB"
WHITE = "#F9FAFB"
MUTED = "#9CA3AF"
RED = "#EF4444"
RED_HOVER = "#DC2626"
GREEN = "#16A34A"


def buka_courses(parent, user_id):

    root = tk.Frame(parent, bg=BG)
    root.pack(fill="both", expand=True)

    course_ids = []

    header = tk.Frame(root, bg=BG)
    header.pack(fill="x", padx=25, pady=(20, 10))

    tk.Label(
        header,
        text="KELOLA MATA KULIAH",
        font=("Arial", 20, "bold"),
        fg=WHITE,
        bg=BG
    ).pack(anchor="w")

    tk.Label(
        header,
        text="Tambahkan dan kelola daftar mata kuliahmu.",
        font=("Arial", 10),
        fg=MUTED,
        bg=BG
    ).pack(anchor="w", pady=(5, 0))

    card_form = tk.Frame(
        root,
        bg=CARD,
        padx=20,
        pady=15
    )

    card_form.pack(
        fill="x",
        padx=25,
        pady=8
    )

    tk.Label(
        card_form,
        text="Tambah / Update Mata Kuliah",
        font=("Arial", 14, "bold"),
        fg=WHITE,
        bg=CARD
    ).pack(anchor="w")

    tk.Label(
        card_form,
        text="Masukkan nama mata kuliah.",
        font=("Arial", 9),
        fg=MUTED,
        bg=CARD
    ).pack(anchor="w", pady=(4, 10))

    entry_course = tk.Entry(
        card_form,
        font=("Arial", 11),
        bg=INPUT,
        fg=WHITE,
        insertbackground=WHITE,
        relief="flat",
        bd=0
    )

    entry_course.pack(
        fill="x",
        ipady=8,
        pady=(0, 12)
    )

    card_list = tk.Frame(
        root,
        bg=CARD,
        padx=20,
        pady=15
    )

    card_list.pack(
        fill="both",
        expand=True,
        padx=25,
        pady=8
    )

    tk.Label(
        card_list,
        text="Daftar Mata Kuliah",
        font=("Arial", 14, "bold"),
        fg=WHITE,
        bg=CARD
    ).pack(anchor="w")

    tk.Label(
        card_list,
        text="Pilih mata kuliah untuk melakukan update atau hapus.",
        font=("Arial", 9),
        fg=MUTED,
        bg=CARD
    ).pack(anchor="w", pady=(4, 10))

    frame_daftar = tk.Frame(card_list, bg=CARD)

    frame_daftar.pack(
        fill="both",
        expand=True
    )

    scrollbar = tk.Scrollbar(frame_daftar)
    scrollbar.pack(side="right", fill="y")

    daftar = tk.Listbox(
        frame_daftar,
        font=("Arial", 11),
        bg=INPUT,
        fg=WHITE,
        selectbackground=ACCENT,
        selectforeground=WHITE,
        activestyle="none",
        relief="flat",
        bd=0,
        yscrollcommand=scrollbar.set
    )

    daftar.pack(
        side="left",
        fill="both",
        expand=True
    )

    scrollbar.config(command=daftar.yview)

    def tampilkan_courses():

        daftar.delete(0, tk.END)
        course_ids.clear()
        entry_course.delete(0, tk.END)

        connection = connect_database()

        if connection is None:
            messagebox.showerror(
                "Error",
                "Koneksi database gagal!",
                parent=root
            )
            return

        cursor = None

        try:
            cursor = connection.cursor(dictionary=True)

            cursor.execute(
                """
                SELECT id, course_name
                FROM courses
                WHERE user_id = %s
                ORDER BY course_name
                """,
                (user_id,)
            )

            courses = cursor.fetchall()

            if not courses:
                daftar.insert(tk.END, "Belum ada mata kuliah.")
                daftar.config(fg=MUTED)
                return

            daftar.config(fg=WHITE)

            for course in courses:
                course_ids.append(course["id"])

                daftar.insert(
                    tk.END,
                    course["course_name"]
                )

        except Exception as e:
            messagebox.showerror(
                "Error",
                str(e),
                parent=root
            )

        finally:
            if cursor:
                cursor.close()

            connection.close()

    def pilih_course(event=None):

        pilihan = daftar.curselection()

        if not pilihan:
            return

        indeks = pilihan[0]

        if indeks >= len(course_ids):
            return

        nama = daftar.get(indeks)

        entry_course.delete(0, tk.END)
        entry_course.insert(0, nama)

    daftar.bind(
        "<<ListboxSelect>>",
        pilih_course
    )

    def tambah_course():

        nama = entry_course.get().strip()

        if not nama:
            messagebox.showwarning(
                "Peringatan",
                "Nama mata kuliah harus diisi!",
                parent=root
            )
            return

        if len(nama) > 100:
            messagebox.showwarning(
                "Peringatan",
                "Nama mata kuliah maksimal 100 karakter!",
                parent=root
            )
            return

        connection = connect_database()

        if connection is None:
            messagebox.showerror(
                "Error",
                "Koneksi database gagal!",
                parent=root
            )
            return

        cursor = None

        try:
            cursor = connection.cursor()

            cursor.execute(
                """
                INSERT INTO courses (user_id, course_name)
                VALUES (%s, %s)
                """,
                (user_id, nama)
            )

            connection.commit()

            messagebox.showinfo(
                "Berhasil",
                "Mata kuliah berhasil ditambahkan!",
                parent=root
            )

            tampilkan_courses()

        except Exception as e:

            connection.rollback()

            pesan = (
                "Mata kuliah tersebut sudah terdaftar."
                if "Duplicate entry" in str(e)
                else str(e)
            )

            messagebox.showerror(
                "Gagal",
                pesan,
                parent=root
            )

        finally:
            if cursor:
                cursor.close()

            connection.close()

    def update_course():

        pilihan = daftar.curselection()

        if not pilihan:
            messagebox.showwarning(
                "Peringatan",
                "Pilih mata kuliah yang ingin diupdate!",
                parent=root
            )
            return

        indeks = pilihan[0]

        if indeks >= len(course_ids):
            return

        nama = entry_course.get().strip()

        if not nama:
            messagebox.showwarning(
                "Peringatan",
                "Nama mata kuliah harus diisi!",
                parent=root
            )
            return

        if len(nama) > 100:
            messagebox.showwarning(
                "Peringatan",
                "Nama mata kuliah maksimal 100 karakter!",
                parent=root
            )
            return

        course_id = course_ids[indeks]

        connection = connect_database()

        if connection is None:
            messagebox.showerror(
                "Error",
                "Koneksi database gagal!",
                parent=root
            )
            return

        cursor = None

        try:
            cursor = connection.cursor()

            cursor.execute(
                """
                UPDATE courses
                SET course_name = %s
                WHERE id = %s AND user_id = %s
                """,
                (nama, course_id, user_id)
            )

            connection.commit()

            messagebox.showinfo(
                "Berhasil",
                "Mata kuliah berhasil diperbarui!",
                parent=root
            )

            tampilkan_courses()

        except Exception as e:

            connection.rollback()

            pesan = (
                "Nama mata kuliah tersebut sudah digunakan."
                if "Duplicate entry" in str(e)
                else str(e)
            )

            messagebox.showerror(
                "Gagal",
                pesan,
                parent=root
            )

        finally:
            if cursor:
                cursor.close()

            connection.close()

    def hapus_course():

        pilihan = daftar.curselection()

        if not pilihan:
            messagebox.showwarning(
                "Peringatan",
                "Pilih mata kuliah yang ingin dihapus!",
                parent=root
            )
            return

        indeks = pilihan[0]

        if indeks >= len(course_ids):
            return

        course_id = course_ids[indeks]

        connection = connect_database()

        if connection is None:
            messagebox.showerror(
                "Error",
                "Koneksi database gagal!",
                parent=root
            )
            return

        cursor = None

        try:
            cursor = connection.cursor()

            cursor.execute(
                """
                SELECT COUNT(*)
                FROM tasks
                WHERE course_id = %s
                AND user_id = %s
                """,
                (course_id, user_id)
            )

            jumlah_tugas = cursor.fetchone()[0]

            if jumlah_tugas > 0:
                messagebox.showwarning(
                    "Tidak Dapat Dihapus",
                    f"Mata kuliah masih memiliki {jumlah_tugas} tugas.\n\n"
                    "Hapus atau pindahkan tugas tersebut terlebih dahulu.",
                    parent=root
                )
                return

            konfirmasi = messagebox.askyesno(
                "Konfirmasi",
                "Yakin ingin menghapus mata kuliah ini?",
                parent=root
            )

            if not konfirmasi:
                return

            cursor.execute(
                """
                DELETE FROM courses
                WHERE id = %s AND user_id = %s
                """,
                (course_id, user_id)
            )

            connection.commit()

            messagebox.showinfo(
                "Berhasil",
                "Mata kuliah berhasil dihapus!",
                parent=root
            )

            tampilkan_courses()

        except Exception as e:

            connection.rollback()

            messagebox.showerror(
                "Error",
                str(e),
                parent=root
            )

        finally:
            if cursor:
                cursor.close()

            connection.close()

    tk.Button(
        card_form,
        text="TAMBAH MATA KULIAH",
        font=("Arial", 10, "bold"),
        fg=WHITE,
        bg=ACCENT,
        activebackground=ACCENT_HOVER,
        activeforeground=WHITE,
        relief="flat",
        bd=0,
        cursor="hand2",
        command=tambah_course
    ).pack(
        fill="x",
        ipady=8
    )

    frame_tombol = tk.Frame(
        card_list,
        bg=CARD
    )

    frame_tombol.pack(
        fill="x",
        pady=(12, 0)
    )

    frame_tombol.columnconfigure(0, weight=1)
    frame_tombol.columnconfigure(1, weight=1)
    frame_tombol.columnconfigure(2, weight=1)

    tk.Button(
        frame_tombol,
        text="UPDATE",
        font=("Arial", 9, "bold"),
        fg=WHITE,
        bg=ACCENT,
        activebackground=ACCENT_HOVER,
        relief="flat",
        bd=0,
        cursor="hand2",
        command=update_course
    ).grid(
        row=0,
        column=0,
        sticky="ew",
        padx=(0, 5),
        ipady=9
    )

    tk.Button(
        frame_tombol,
        text="HAPUS",
        font=("Arial", 9, "bold"),
        fg=WHITE,
        bg=RED,
        activebackground=RED_HOVER,
        relief="flat",
        bd=0,
        cursor="hand2",
        command=hapus_course
    ).grid(
        row=0,
        column=1,
        sticky="ew",
        padx=5,
        ipady=9
    )

    tk.Button(
        frame_tombol,
        text="REFRESH",
        font=("Arial", 9, "bold"),
        fg=WHITE,
        bg=GREEN,
        activebackground=GREEN,
        relief="flat",
        bd=0,
        cursor="hand2",
        command=tampilkan_courses
    ).grid(
        row=0,
        column=2,
        sticky="ew",
        padx=(5, 0),
        ipady=9
    )

    tampilkan_courses()

    return root
