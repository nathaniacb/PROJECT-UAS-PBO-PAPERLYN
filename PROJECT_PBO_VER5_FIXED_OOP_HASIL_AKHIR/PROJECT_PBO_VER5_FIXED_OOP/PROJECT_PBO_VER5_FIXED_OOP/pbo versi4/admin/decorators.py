"""
admin/decorators.py

Custom decorators untuk semua route admin.

PERBAIKAN BUG CRITICAL (Redirect):
    Bug sebelumnya: @login_required bawaan Flask-Login (atau decorator buatan
    yang salah) me-redirect ke halaman login USER/PEMBELI, bukan admin.

    Root cause: Decorator lama menggunakan url_for('auth.login_page_user')
    atau tidak sama sekali mengecek session['admin_id'] secara terpisah dari
    session['user_id'], sehingga user yang belum login admin dikirim ke
    halaman login pembeli.

    FIX:
    1. Gunakan hanya session['admin_id'] sebagai penanda admin login — BUKAN
       session['user_id'] yang digunakan oleh sistem pembeli.
    2. Redirect SELALU ke url_for('admin_auth.login') — halaman login admin.
    3. Tambah cek session.get('role') == 'admin' sebagai double protection.
    4. Jika ada user_id (pembeli) di session tapi tidak ada admin_id, tolak
       akses dan redirect ke halaman login admin (bukan login pembeli).
"""

from functools import wraps
from flask import session, redirect, url_for, flash


# ─────────────────────────────────────────────────────────────────────────────
# DECORATOR UTAMA
# ─────────────────────────────────────────────────────────────────────────────

def admin_required(f):
    """
    Decorator wajib untuk semua route admin yang butuh proteksi login.

    Memeriksa:
      1. Apakah 'admin_id' ada di session?  → belum login, redirect ke admin login
      2. Apakah role == 'admin'?            → role salah, clear & redirect

    BUG FIX: Redirect SELALU ke 'admin_auth.login', TIDAK PERNAH ke
    'auth.login_page_user' (halaman login pembeli).

    Usage:
        @admin_books_bp.route('/list')
        @admin_required
        def list_books():
            ...
    """
    @wraps(f)
    def decorated_function(*args, **kwargs):
        # Cek keberadaan admin_id di session (bukan user_id)
        if 'admin_id' not in session:
            flash('Silakan login sebagai admin terlebih dahulu.', 'error')
            # ✅ FIX: redirect ke login ADMIN, bukan login user
            return redirect(url_for('admin_auth.login'))

        # Double check: pastikan role adalah 'admin'
        if session.get('role') != 'admin':
            flash('Akses ditolak. Anda harus login sebagai admin.', 'error')
            session.clear()  # Bersihkan session yang mungkin corrupted
            # ✅ FIX: redirect ke login ADMIN
            return redirect(url_for('admin_auth.login'))

        # Session valid → lanjutkan ke route handler
        return f(*args, **kwargs)

    return decorated_function


def check_admin_session(f):
    """
    Decorator yang lebih ketat dari admin_required.
    Digunakan untuk operasi sensitif (delete, execute, dsb.).

    Selain admin_id dan role, juga memverifikasi admin_name ada di session
    (memastikan session tidak setengah-setengah / corrupted).

    Usage:
        @admin_books_bp.route('/delete-execute/<int:id_buku>', methods=['POST'])
        @check_admin_session
        def delete_book_execute(id_buku):
            ...
    """
    @wraps(f)
    def decorated_function(*args, **kwargs):
        # Cek admin_id
        if 'admin_id' not in session:
            flash('Session admin tidak valid. Silakan login kembali.', 'error')
            return redirect(url_for('admin_auth.login'))

        # Cek admin_name (pastikan session tidak setengah-jadi)
        if 'admin_name' not in session:
            flash('Session admin tidak lengkap. Silakan login kembali.', 'error')
            session.clear()
            return redirect(url_for('admin_auth.login'))

        # Cek role
        if session.get('role') != 'admin':
            flash('Akses ditolak.', 'error')
            session.clear()
            return redirect(url_for('admin_auth.login'))

        return f(*args, **kwargs)

    return decorated_function


def prevent_admin_user_conflict(f):
    """
    Decorator untuk mencegah konflik session admin ↔ user pembeli.

    Digunakan di route login admin untuk memastikan tidak ada user
    pembeli yang sudah login mencoba mengakses panel admin tanpa logout.

    Skenario yang ditangani:
      - Ada user_id (pembeli) di session, tapi tidak ada admin_id → tolak,
        redirect ke login admin (bukan langsung masuk).
      - Sudah ada admin_id yang valid → izinkan (akan di-redirect ke dashboard
        oleh logika di route login).
      - Tidak ada session sama sekali → lanjutkan (tampilkan form login).

    Usage:
        @admin_auth_bp.route('/login', methods=['GET', 'POST'])
        @prevent_admin_user_conflict
        def login():
            ...
    """
    @wraps(f)
    def decorated_function(*args, **kwargs):
        # Jika ada user pembeli yang login tapi bukan admin
        if 'user_id' in session and 'admin_id' not in session:
            flash(
                'Anda sedang login sebagai pembeli. '
                'Silakan logout terlebih dahulu untuk masuk sebagai admin.',
                'info'
            )
            # Tetap arahkan ke form login admin — biarkan admin memutuskan
            # (tidak auto-logout pembeli karena itu di sisi user)
            # Route login akan menampilkan form biasa
        return f(*args, **kwargs)

    return decorated_function


def admin_optional(f):
    """
    Decorator untuk route yang bisa diakses admin maupun non-admin,
    tetapi memberikan behaviour berbeda berdasarkan status login.

    Di dalam route handler, gunakan session.get('admin_id') untuk
    membedakan admin dari pengunjung biasa.

    Usage:
        @admin_optional
        def public_stats():
            if session.get('admin_id'):
                # tampilkan data lengkap untuk admin
                ...
            else:
                # tampilkan data publik
                ...
    """
    @wraps(f)
    def decorated_function(*args, **kwargs):
        return f(*args, **kwargs)

    return decorated_function
