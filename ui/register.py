
import tkinter as tk
from tkinter import messagebox
import mysql.connector
import bcrypt

from config.database import connect_database


def buka_registrasi(parent=None):

    if parent:
        root = tk.Toplevel(parent)
    else:
        root = tk.Tk()

    root.title("Registrasi - Student Task Management")
    root.geometry("500x500")
    root.resizable(False, False)

    BG = "#111827"
    CARD = "#1F2937"
    TEXT = "#FFFFFF"
    INPUT = "#374151"
    BUTTON = "#2563EB"

    root.configure(bg=BG)

    def tutup_registrasi():
        root.destroy()

        if parent:
            parent.deiconify()

    root.protocol("WM_DELETE_WINDOW", tutup_registrasi)

    tk.Label(
        root,
        text="REGISTRASI AKUN",
        font=("Arial", 20, "bold"),
        bg=BG,
        fg=TEXT
    ).pack(pady=25)

    frame = tk.Frame(root, bg=CARD, padx=30, pady=25)
    frame.pack(padx=40, fill="both", expand=True)

    tk.Label(
        frame,
        text="Nama Lengkap",
        font=("Arial", 10),
        bg=CARD,
        fg=TEXT
    ).pack(anchor="w")

    entry_nama = tk.Entry(
        frame,
        font=("Arial", 11),
        bg=INPUT,
        fg=TEXT,
        insertbackground=TEXT,
        relief="flat"
    )
    entry_nama.pack(fill="x", pady=(5, 15), ipady=7)

    tk.Label(
        frame,
        text="Email",
        font=("Arial", 10),
        bg=CARD,
        fg=TEXT
    ).pack(anchor="w")

    entry_email = tk.Entry(
        frame,
        font=("Arial", 11),
        bg=INPUT,
        fg=TEXT,
        insertbackground=TEXT,
        relief="flat"
    )
    entry_email.pack(fill="x", pady=(5, 15), ipady=7)

    tk.Label(
        frame,
        text="Password",
        font=("Arial", 10),
        bg=CARD,
        fg=TEXT
    ).pack(anchor="w")

    entry_password = tk.Entry(
        frame,
        font=("Arial", 11),
        bg=INPUT,
        fg=TEXT,
        insertbackground=TEXT,
        relief="flat",
        show="*"
    )
    entry_password.pack(fill="x", pady=(5, 20), ipady=7)

    def daftar():

        nama = entry_nama.get().strip()
        email = entry_email.get().strip().lower()
        password = entry_password.get()

        if not nama or not email or not password:
            messagebox.showwarning(
                "Peringatan",
                "Semua kolom harus diisi!"
            )
            return

        if len(nama) > 100:
            messagebox.showwarning(
                "Peringatan",
                "Nama maksimal 100 karakter!"
            )
            return

        if "@" not in email or "." not in email.split("@")[-1]:
            messagebox.showwarning(
                "Peringatan",
                "Format email tidak valid!"
            )
            return

        if len(email) > 100:
            messagebox.showwarning(
                "Peringatan",
                "Email maksimal 100 karakter!"
            )
            return

        if len(password) < 8:
            messagebox.showwarning(
                "Peringatan",
                "Password minimal 8 karakter!"
            )
            return

        if len(password.encode("utf-8")) > 72:
            messagebox.showwarning(
                "Peringatan",
                "Password terlalu panjang!"
            )
            return

        password_hash = bcrypt.hashpw(
            password.encode("utf-8"),
            bcrypt.gensalt()
        ).decode("utf-8")

        connection = None
        cursor = None

        try:

            connection = connect_database()

            if connection is None:
                messagebox.showerror(
                    "Error",
                    "Tidak dapat terhubung ke database!"
                )
                return

            cursor = connection.cursor()

            query = """
                INSERT INTO users (name, email, password_hash)
                VALUES (%s, %s, %s)
            """

            values = (nama, email, password_hash)

            cursor.execute(query, values)
            connection.commit()

            messagebox.showinfo(
                "Berhasil",
                "Registrasi berhasil! Silakan login."
            )

            entry_nama.delete(0, tk.END)
            entry_email.delete(0, tk.END)
            entry_password.delete(0, tk.END)

            tutup_registrasi()

        except mysql.connector.IntegrityError as e:

            if e.errno == 1062:
                messagebox.showwarning(
                    "Peringatan",
                    "Email sudah terdaftar!"
                )
            else:
                print("Kesalahan database:", e)

                messagebox.showerror(
                    "Error",
                    "Terjadi kesalahan saat menyimpan data."
                )

            if connection:
                connection.rollback()

        except Exception as e:

            print("Terjadi kesalahan registrasi:", e)

            messagebox.showerror(
                "Error",
                "Terjadi kesalahan saat registrasi. Silakan coba kembali."
            )

            if connection:
                connection.rollback()

        finally:

            if cursor:
                cursor.close()

            if connection and connection.is_connected():
                connection.close()

    tk.Button(
        frame,
        text="DAFTAR",
        font=("Arial", 11, "bold"),
        bg=BUTTON,
        fg=TEXT,
        activebackground="#1D4ED8",
        activeforeground=TEXT,
        relief="flat",
        cursor="hand2",
        command=daftar
    ).pack(fill="x", ipady=8, pady=(5, 10))

    tk.Button(
        frame,
        text="KEMBALI",
        font=("Arial", 10),
        bg=CARD,
        fg=TEXT,
        activebackground=CARD,
        activeforeground=TEXT,
        relief="flat",
        cursor="hand2",
        command=tutup_registrasi
    ).pack(pady=5)

    return root
