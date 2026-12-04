
import tkinter as tk
from tkinter import messagebox
from config.database import connect_database
from ui.dashboard import buka_dashboard
import bcrypt
import hashlib
import hmac



BG = "#111827"
CARD = "#1F2937"
INPUT = "#374151"
ACCENT = "#3B82F6"
ACCENT_HOVER = "#2563EB"
WHITE = "#F9FAFB"
MUTED = "#9CA3AF"


def buka_login():

    root = tk.Tk()
    root.title("Login - Student Task Management")
    root.geometry("500x650")
    root.resizable(False, False)
    root.configure(bg=BG)


    container = tk.Frame(root, bg=BG)
    container.pack(expand=True, fill="both", padx=45)

    tk.Label(
        container,
        text="STUDENT TASK",
        font=("Arial", 24, "bold"),
        fg=WHITE,
        bg=BG
    ).pack(pady=(35, 0))

    tk.Label(
        container,
        text="MANAGEMENT",
        font=("Arial", 24, "bold"),
        fg=ACCENT,
        bg=BG
    ).pack()

    tk.Label(
        container,
        text="Masuk untuk mengelola tugas kuliahmu",
        font=("Arial", 10),
        fg=MUTED,
        bg=BG
    ).pack(pady=(8, 25))


    card = tk.Frame(
        container,
        bg=CARD,
        padx=30,
        pady=25
    )
    card.pack(fill="x")

    tk.Label(
        card,
        text="Selamat Datang!",
        font=("Arial", 18, "bold"),
        fg=WHITE,
        bg=CARD
    ).pack(anchor="w")

    tk.Label(
        card,
        text="Silakan login ke akun Anda",
        font=("Arial", 10),
        fg=MUTED,
        bg=CARD
    ).pack(anchor="w", pady=(5, 20))


    tk.Label(
        card,
        text="Email",
        font=("Arial", 10, "bold"),
        fg=WHITE,
        bg=CARD
    ).pack(anchor="w")

    entry_email = tk.Entry(
        card,
        font=("Arial", 11),
        bg=INPUT,
        fg=WHITE,
        insertbackground=WHITE,
        relief="flat",
        bd=0
    )
    entry_email.pack(fill="x", ipady=10, pady=(7, 15))

    tk.Label(
        card,
        text="Password",
        font=("Arial", 10, "bold"),
        fg=WHITE,
        bg=CARD
    ).pack(anchor="w")

    entry_password = tk.Entry(
        card,
        font=("Arial", 11),
        show="*",
        bg=INPUT,
        fg=WHITE,
        insertbackground=WHITE,
        relief="flat",
        bd=0
    )
    entry_password.pack(fill="x", ipady=10, pady=(7, 20))


    def login():

        email = entry_email.get().strip().lower()
        password = entry_password.get()

        if not email or not password:
            messagebox.showwarning(
                "Peringatan",
                "Email dan password harus diisi!"
            )
            return

        connection = connect_database()

        if connection is None:
            messagebox.showerror(
                "Error",
                "Koneksi database gagal!"
            )
            return

        cursor = None
        user_login = None

        try:
            cursor = connection.cursor(dictionary=True)

            cursor.execute(
                """
                SELECT id, name, email, password_hash
                FROM users
                WHERE email = %s
                """,
                (email,)
            )

            user = cursor.fetchone()

            if not user:
                messagebox.showerror(
                    "Login Gagal",
                    "Email atau password salah!"
                )
                return

            stored_hash = user["password_hash"]

            if stored_hash.startswith(("$2a$", "$2b$", "$2y$")):

                password_valid = bcrypt.checkpw(
                    password.encode("utf-8"),
                    stored_hash.encode("utf-8")
                )

            else:
                old_hash = hashlib.sha256(
                    password.encode("utf-8")
                ).hexdigest()

                password_valid = hmac.compare_digest(
                    old_hash,
                    stored_hash
                )

                if password_valid:

                    new_hash = bcrypt.hashpw(
                        password.encode("utf-8"),
                        bcrypt.gensalt()
                    ).decode("utf-8")

                    cursor.execute(
                        """
                        UPDATE users
                        SET password_hash = %s
                        WHERE id = %s
                        """,
                        (new_hash, user["id"])
                    )

                    connection.commit()

            if password_valid:
                user_login = {
                    "id": user["id"],
                    "name": user["name"]
                }

            else:
                messagebox.showerror(
                    "Login Gagal",
                    "Email atau password salah!"
                )

        except Exception as e:
            print("Terjadi kesalahan login:", e)

            messagebox.showerror(
                "Error",
                "Terjadi kesalahan saat login. Silahkan coba kembali."
            )

        finally:
            if cursor:
                cursor.close()

            connection.close()

        if user_login:

            messagebox.showinfo(
                "Login Berhasil",
                f"Selamat datang, {user_login['name']}!"
            )

            root.destroy()

            buka_dashboard(
                user_login["name"],
                user_login["id"]
            )

    tk.Button(
        card,
        text="LOGIN",
        font=("Arial", 11, "bold"),
        fg=WHITE,
        bg=ACCENT,
        activebackground=ACCENT_HOVER,
        activeforeground=WHITE,
        relief="flat",
        bd=0,
        cursor="hand2",
        command=login
    ).pack(fill="x", ipady=9)


    tk.Label(
        container,
        text="Belum memiliki akun?",
        font=("Arial", 10),
        fg=MUTED,
        bg=BG
    ).pack(pady=(20, 5))

    def menuju_registrasi():

        root.withdraw()

        from ui.register import buka_registrasi
        buka_registrasi(root)

    tk.Button(
        container,
        text="Buat Akun Baru",
        font=("Arial", 10, "bold"),
        fg=ACCENT,
        bg=BG,
        activebackground=BG,
        activeforeground=ACCENT_HOVER,
        relief="flat",
        bd=0,
        cursor="hand2",
        command=menuju_registrasi
    ).pack()

    entry_email.focus_set()

    root.mainloop()


if __name__ == "__main__":
    buka_login()
