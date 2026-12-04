
import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime
from config.database import connect_database


BG = "#111827"
CARD = "#1F2937"
INPUT = "#374151"
ACCENT = "#3B82F6"
ACCENT_HOVER = "#2563EB"
WHITE = "#F9FAFB"
MUTED = "#9CA3AF"
GREEN = "#16A34A"
GREEN_HOVER = "#15803D"
RED = "#EF4444"
RED_HOVER = "#DC2626"
GRAY_BUTTON = "#4B5563"


def buka_tasks(parent, user_id):


    root = tk.Frame(parent, bg=BG)
    root.pack(fill="both", expand=True)


    style = ttk.Style(root)
    style.theme_use("clam")

    style.configure(
        "Dark.TCombobox",
        fieldbackground=INPUT,
        background=INPUT,
        foreground=WHITE,
        arrowcolor=WHITE,
        bordercolor=INPUT,
        lightcolor=INPUT,
        darkcolor=INPUT,
        padding=7
    )

    style.map(
        "Dark.TCombobox",
        fieldbackground=[("readonly", INPUT)],
        foreground=[("readonly", WHITE)],
        selectbackground=[("readonly", ACCENT)],
        selectforeground=[("readonly", WHITE)]
    )

    style.configure(
        "Dark.Treeview",
        background=INPUT,
        foreground=WHITE,
        fieldbackground=INPUT,
        rowheight=30,
        borderwidth=0,
        font=("Arial", 9)
    )

    style.configure(
        "Dark.Treeview.Heading",
        background=CARD,
        foreground=WHITE,
        font=("Arial", 9, "bold"),
        relief="flat",
        padding=8
    )

    style.map(
        "Dark.Treeview",
        background=[("selected", ACCENT)],
        foreground=[("selected", WHITE)]
    )

    style.configure(
        "Dark.Vertical.TScrollbar",
        background=INPUT,
        troughcolor=CARD,
        bordercolor=CARD,
        arrowcolor=WHITE
    )

    course_map = {}


    header = tk.Frame(root, bg=BG)
    header.pack(fill="x", padx=25, pady=(20, 10))

    tk.Label(
        header,
        text="KELOLA TUGAS MAHASISWA",
        font=("Arial", 20, "bold"),
        fg=WHITE,
        bg=BG
    ).pack(anchor="w")

    tk.Label(
        header,
        text="Atur, pantau, dan selesaikan tugas kuliahmu.",
        font=("Arial", 10),
        fg=MUTED,
        bg=BG
    ).pack(anchor="w", pady=(5, 0))

    frame_form = tk.Frame(
        root,
        bg=CARD,
        padx=18,
        pady=12
    )

    frame_form.pack(
        fill="x",
        padx=25,
        pady=8
    )

    tk.Label(
        frame_form,
        text="Form Data Tugas",
        font=("Arial", 14, "bold"),
        fg=WHITE,
        bg=CARD
    ).grid(
        row=0,
        column=0,
        columnspan=4,
        sticky="w",
        pady=(0, 8)
    )

    def buat_label(parent, teks, baris, kolom):

        tk.Label(
            parent,
            text=teks,
            font=("Arial", 9, "bold"),
            fg=WHITE,
            bg=CARD
        ).grid(
            row=baris,
            column=kolom,
            sticky="w",
            pady=5
        )

    def buat_entry(parent):

        return tk.Entry(
            parent,
            font=("Arial", 10),
            bg=INPUT,
            fg=WHITE,
            insertbackground=WHITE,
            relief="flat",
            bd=0
        )

    buat_label(frame_form, "Judul Tugas", 1, 0)

    entry_title = buat_entry(frame_form)

    entry_title.grid(
        row=1,
        column=1,
        padx=(10, 20),
        sticky="ew",
        ipady=7
    )

    buat_label(frame_form, "Mata Kuliah", 1, 2)

    combo_course = ttk.Combobox(
        frame_form,
        state="readonly",
        style="Dark.TCombobox",
        font=("Arial", 10)
    )

    combo_course.grid(
        row=1,
        column=3,
        padx=(10, 0),
        sticky="ew"
    )

    buat_label(frame_form, "Deskripsi", 2, 0)

    entry_description = buat_entry(frame_form)

    entry_description.grid(
        row=2,
        column=1,
        padx=(10, 20),
        sticky="ew",
        ipady=7
    )

    buat_label(frame_form, "Deadline", 2, 2)

    entry_deadline = buat_entry(frame_form)

    entry_deadline.grid(
        row=2,
        column=3,
        padx=(10, 0),
        sticky="ew",
        ipady=7
    )

    buat_label(frame_form, "Prioritas", 3, 0)

    combo_priority = ttk.Combobox(
        frame_form,
        values=["Rendah", "Sedang", "Tinggi"],
        state="readonly",
        style="Dark.TCombobox",
        font=("Arial", 10)
    )

    combo_priority.grid(
        row=3,
        column=1,
        padx=(10, 20),
        sticky="ew"
    )

    combo_priority.set("Sedang")

    buat_label(frame_form, "Status", 3, 2)

    combo_status = ttk.Combobox(
        frame_form,
        values=["Belum Selesai", "Selesai"],
        state="readonly",
        style="Dark.TCombobox",
        font=("Arial", 10)
    )

    combo_status.grid(
        row=3,
        column=3,
        padx=(10, 0),
        sticky="ew"
    )

    combo_status.set("Belum Selesai")

    tk.Label(
        frame_form,
        text="Format deadline: YYYY-MM-DD HH:MM:SS | Contoh: 2026-12-10 23:59:00",
        font=("Arial", 8),
        fg=MUTED,
        bg=CARD
    ).grid(
        row=4,
        column=1,
        columnspan=3,
        sticky="w",
        pady=(8, 0)
    )

    frame_form.grid_columnconfigure(1, weight=1)
    frame_form.grid_columnconfigure(3, weight=1)


    frame_filter = tk.Frame(root, bg=BG)

    frame_filter.pack(
        fill="x",
        padx=25,
        pady=(8, 4)
    )

    tk.Label(
        frame_filter,
        text="Filter Status:",
        font=("Arial", 10, "bold"),
        fg=WHITE,
        bg=BG
    ).pack(side="left", padx=(0, 10))

    combo_filter = ttk.Combobox(
        frame_filter,
        values=[
            "Semua",
            "Belum Selesai",
            "Selesai"
        ],
        width=20,
        state="readonly",
        style="Dark.TCombobox",
        font=("Arial", 9)
    )

    combo_filter.pack(side="left")
    combo_filter.set("Semua")


    frame_table_card = tk.Frame(
        root,
        bg=CARD,
        padx=15,
        pady=12
    )

    frame_table_card.pack(
        fill="both",
        expand=True,
        padx=25,
        pady=7
    )

    tk.Label(
        frame_table_card,
        text="Daftar Semua Tugas",
        font=("Arial", 14, "bold"),
        fg=WHITE,
        bg=CARD
    ).pack(anchor="w")

    tk.Label(
        frame_table_card,
        text="Pilih tugas untuk mengubah atau menghapus data.",
        font=("Arial", 9),
        fg=MUTED,
        bg=CARD
    ).pack(anchor="w", pady=(4, 10))

    frame_table = tk.Frame(
        frame_table_card,
        bg=CARD
    )

    frame_table.pack(
        fill="both",
        expand=True
    )

    columns = (
        "id",
        "title",
        "course",
        "deadline",
        "priority",
        "status"
    )

    table = ttk.Treeview(
        frame_table,
        columns=columns,
        show="headings",
        height=6,
        style="Dark.Treeview"
    )

    headings = {
        "id": "ID",
        "title": "Judul Tugas",
        "course": "Mata Kuliah",
        "deadline": "Deadline",
        "priority": "Prioritas",
        "status": "Status"
    }

    for col, heading in headings.items():
        table.heading(col, text=heading)

    table.column("id", width=40, anchor="center")
    table.column("title", width=150)
    table.column("course", width=130)
    table.column("deadline", width=145, anchor="center")
    table.column("priority", width=85, anchor="center")
    table.column("status", width=110, anchor="center")

    scrollbar = ttk.Scrollbar(
        frame_table,
        orient="vertical",
        command=table.yview,
        style="Dark.Vertical.TScrollbar"
    )

    table.configure(
        yscrollcommand=scrollbar.set
    )

    table.pack(
        side="left",
        fill="both",
        expand=True
    )

    scrollbar.pack(
        side="right",
        fill="y"
    )

    table.tag_configure(
        "selesai",
        foreground="#86EFAC"
    )

    table.tag_configure(
        "belum",
        foreground="#FCD34D"
    )


    def tampilkan_courses():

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

            course_map.clear()

            for course in courses:
                course_map[course["course_name"]] = course["id"]

            combo_course["values"] = list(course_map.keys())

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


    def tampilkan_tasks():

        for item in table.get_children():
            table.delete(item)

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

            query = """
                SELECT
                    tasks.id,
                    tasks.title,
                    courses.course_name,
                    tasks.deadline,
                    tasks.priority,
                    tasks.status
                FROM tasks
                JOIN courses
                    ON tasks.course_id = courses.id
                    AND tasks.user_id = courses.user_id
                WHERE tasks.user_id = %s
            """

            parameter = [user_id]

            status_filter = combo_filter.get()

            if status_filter != "Semua":
                query += " AND tasks.status = %s"
                parameter.append(status_filter)

            query += " ORDER BY tasks.deadline ASC"

            cursor.execute(
                query,
                tuple(parameter)
            )

            tasks = cursor.fetchall()

            for task in tasks:

                tag = (
                    "selesai"
                    if task["status"] == "Selesai"
                    else "belum"
                )

                table.insert(
                    "",
                    tk.END,
                    values=(
                        task["id"],
                        task["title"],
                        task["course_name"],
                        task["deadline"],
                        task["priority"],
                        task["status"]
                    ),
                    tags=(tag,)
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


    combo_filter.bind(
        "<<ComboboxSelected>>",
        lambda event: tampilkan_tasks()
    )


    def validasi_deadline(deadline):

        try:
            datetime.strptime(
                deadline,
                "%Y-%m-%d %H:%M:%S"
            )

            return True

        except ValueError:
            return False


    def bersihkan_form():

        entry_title.delete(0, tk.END)
        entry_description.delete(0, tk.END)
        entry_deadline.delete(0, tk.END)

        combo_course.set("")
        combo_priority.set("Sedang")
        combo_status.set("Belum Selesai")

        for item in table.selection():
            table.selection_remove(item)

    def refresh_data():

        tampilkan_courses()
        tampilkan_tasks()
        bersihkan_form()

        messagebox.showinfo(
            "Berhasil",
            "Data berhasil diperbarui!",
            parent=root
        )


    def tambah_task():

        title = entry_title.get().strip()
        description = entry_description.get().strip()
        deadline = entry_deadline.get().strip()
        course_name = combo_course.get()
        priority = combo_priority.get()
        status = combo_status.get()

        if not title or not deadline or not course_name:
            messagebox.showwarning(
                "Peringatan",
                "Judul, mata kuliah, dan deadline wajib diisi!",
                parent=root
            )
            return

        if course_name not in course_map:
            messagebox.showwarning(
                "Peringatan",
                "Pilih mata kuliah yang tersedia!",
                parent=root
            )
            return

        if not validasi_deadline(deadline):
            messagebox.showwarning(
                "Format Deadline Salah",
                "Gunakan format:\nYYYY-MM-DD HH:MM:SS\n\n"
                "Contoh: 2026-12-10 23:59:00",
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
                INSERT INTO tasks
                (
                    user_id,
                    course_id,
                    title,
                    description,
                    deadline,
                    priority,
                    status
                )
                VALUES (%s, %s, %s, %s, %s, %s, %s)
                """,
                (
                    user_id,
                    course_map[course_name],
                    title,
                    description,
                    deadline,
                    priority,
                    status
                )
            )

            connection.commit()

            messagebox.showinfo(
                "Berhasil",
                "Tugas berhasil ditambahkan!",
                parent=root
            )

            bersihkan_form()
            tampilkan_tasks()

        except Exception as e:
            connection.rollback()

            messagebox.showerror(
                "Gagal",
                str(e),
                parent=root
            )

        finally:
            if cursor:
                cursor.close()

            connection.close()


    def pilih_task(event):

        pilihan = table.selection()

        if not pilihan:
            return

        data = table.item(
            pilihan[0],
            "values"
        )

        entry_title.delete(0, tk.END)
        entry_title.insert(0, data[1])

        combo_course.set(data[2])

        entry_deadline.delete(0, tk.END)
        entry_deadline.insert(0, data[3])

        combo_priority.set(data[4])
        combo_status.set(data[5])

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
                SELECT description
                FROM tasks
                WHERE id = %s AND user_id = %s
                """,
                (data[0], user_id)
            )

            result = cursor.fetchone()

            entry_description.delete(0, tk.END)

            if result and result[0]:
                entry_description.insert(0, result[0])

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


    def update_task():

        pilihan = table.selection()

        if not pilihan:
            messagebox.showwarning(
                "Peringatan",
                "Pilih tugas yang ingin diubah!",
                parent=root
            )
            return

        data = table.item(
            pilihan[0],
            "values"
        )

        task_id = data[0]

        title = entry_title.get().strip()
        description = entry_description.get().strip()
        deadline = entry_deadline.get().strip()
        course_name = combo_course.get()
        priority = combo_priority.get()
        status = combo_status.get()

        if not title or not deadline or course_name not in course_map:
            messagebox.showwarning(
                "Peringatan",
                "Lengkapi data tugas terlebih dahulu!",
                parent=root
            )
            return

        if not validasi_deadline(deadline):
            messagebox.showwarning(
                "Format Deadline Salah",
                "Gunakan format YYYY-MM-DD HH:MM:SS",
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
                UPDATE tasks
                SET
                    course_id = %s,
                    title = %s,
                    description = %s,
                    deadline = %s,
                    priority = %s,
                    status = %s
                WHERE id = %s AND user_id = %s
                """,
                (
                    course_map[course_name],
                    title,
                    description,
                    deadline,
                    priority,
                    status,
                    task_id,
                    user_id
                )
            )

            connection.commit()

            messagebox.showinfo(
                "Berhasil",
                "Data tugas berhasil diperbarui!",
                parent=root
            )

            bersihkan_form()
            tampilkan_tasks()

        except Exception as e:
            connection.rollback()

            messagebox.showerror(
                "Gagal",
                str(e),
                parent=root
            )

        finally:
            if cursor:
                cursor.close()

            connection.close()


    def hapus_task():

        pilihan = table.selection()

        if not pilihan:
            messagebox.showwarning(
                "Peringatan",
                "Pilih tugas yang ingin dihapus!",
                parent=root
            )
            return

        data = table.item(
            pilihan[0],
            "values"
        )

        task_id = data[0]

        konfirmasi = messagebox.askyesno(
            "Konfirmasi",
            "Yakin ingin menghapus tugas ini?",
            parent=root
        )

        if not konfirmasi:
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
                DELETE FROM tasks
                WHERE id = %s AND user_id = %s
                """,
                (task_id, user_id)
            )

            connection.commit()

            messagebox.showinfo(
                "Berhasil",
                "Tugas berhasil dihapus!",
                parent=root
            )

            bersihkan_form()
            tampilkan_tasks()

        except Exception as e:
            connection.rollback()

            messagebox.showerror(
                "Gagal",
                str(e),
                parent=root
            )

        finally:
            if cursor:
                cursor.close()

            connection.close()


    frame_button = tk.Frame(
        root,
        bg=BG
    )

    frame_button.pack(
        fill="x",
        padx=25,
        pady=(5, 15)
    )

    def buat_tombol(parent, teks, warna, hover, perintah):

        return tk.Button(
            parent,
            text=teks,
            font=("Arial", 8, "bold"),
            fg=WHITE,
            bg=warna,
            activebackground=hover,
            activeforeground=WHITE,
            relief="flat",
            bd=0,
            cursor="hand2",
            width=14,
            command=perintah
        )

    buat_tombol(
        frame_button,
        "TAMBAH TUGAS",
        ACCENT,
        ACCENT_HOVER,
        tambah_task
    ).pack(side="left", padx=(0, 5), ipady=8)

    buat_tombol(
        frame_button,
        "UPDATE TUGAS",
        GREEN,
        GREEN_HOVER,
        update_task
    ).pack(side="left", padx=5, ipady=8)

    buat_tombol(
        frame_button,
        "HAPUS TUGAS",
        RED,
        RED_HOVER,
        hapus_task
    ).pack(side="left", padx=5, ipady=8)

    buat_tombol(
        frame_button,
        "BERSIHKAN FORM",
        GRAY_BUTTON,
        "#374151",
        bersihkan_form
    ).pack(side="left", padx=5, ipady=8)

    buat_tombol(
        frame_button,
        "REFRESH DATA",
        ACCENT,
        ACCENT_HOVER,
        refresh_data
    ).pack(side="left", padx=5, ipady=8)


    table.bind(
        "<<TreeviewSelect>>",
        pilih_task
    )

    tampilkan_courses()
    tampilkan_tasks()

    return root
