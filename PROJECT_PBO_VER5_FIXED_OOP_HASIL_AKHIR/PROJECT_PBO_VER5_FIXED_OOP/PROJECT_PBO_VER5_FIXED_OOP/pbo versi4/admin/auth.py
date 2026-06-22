"""
admin/auth.py

Modul Authentication Admin — File tunggal untuk semua hal terkait auth admin.

Tanggung jawab file ini:
1. Mendefinisikan Blueprint admin_auth_bp
  2. Mendefinisikan route HTTP (GET/POST) untuk login & logout
  3. Memanggil AdminAuthService (OOP service layer) untuk business logic
  4. Mengelola Flask session (set / clear)
  5. Render template dan flash messages

Yang TIDAK ada di sini (sudah dipisahkan):
  - Logika verifikasi password → services/admin_auth_service.py
  - Koneksi database → services/admin_auth_service.py + models/database.py
  - Dekorator akses → admin/decorators.py

Dengan demikian file ini tipis & bersih (thin controller pattern).
"""

from flask import (
    Blueprint, render_template, request,
    redirect, url_for, session, flash
)
from admin.services.admin_auth_service import AdminAuthService
from admin.decorators import (
    admin_required,
    check_admin_session,
    prevent_admin_user_conflict,
)

# ─── Blueprint ────────────────────────────────────────────────────────────────
admin_auth_bp = Blueprint(
    'admin_auth', __name__,
    url_prefix='/admin/auth',
    template_folder='templates',
)

# ─── Instansiasi Service (OOP) ────────────────────────────────────────────────
# AdminAuthService mengimplementasikan 4 pilar OOP:
#   Abstraksi    → mewarisi BaseAuthService (ABC)
#   Enkapsulasi  → atribut _role, __db_table, method _verify_password dst.
#   Inheritance  → AdminAuthService extends BaseAuthService
#   Polimorfisme → override authenticate_user, create_session, verify_session
auth_service = AdminAuthService()


# ─────────────────────────────────────────────────────────────────────────────
# ROUTE: LOGIN
# ─────────────────────────────────────────────────────────────────────────────

@admin_auth_bp.route('/login', methods=['GET', 'POST'])
@prevent_admin_user_conflict
def login():
    """
    Admin login — GET menampilkan form, POST memproses autentikasi.

    Flow POST:
      1. Ambil email & password dari form (no JS)
      2. Validasi tidak kosong → flash error + redirect ke form
      3. Panggil auth_service.authenticate_user() → query DB + bcrypt verify
      4. Jika gagal → flash error + redirect
      5. Jika berhasil → auth_service.create_session() → simpan ke Flask session
      6. Redirect ke dashboard
    """
    # Jika sudah login sebagai admin, langsung ke dashboard
    if 'admin_id' in session and session.get('role') == 'admin':
        return redirect(url_for('admin_dashboard.dashboard'))

    # ── GET: Tampilkan form login ────────────────────────────────────────────
    if request.method == 'GET':
        return render_template('admin_login.html')

    # ── POST: Proses autentikasi ─────────────────────────────────────────────
    email    = request.form.get('email', '').strip()
    password = request.form.get('password', '')

    # Validasi form tidak kosong (tanpa JS)
    if not email or not password:
        flash('Email dan password harus diisi!', 'error')
        return redirect(url_for('admin_auth.login'))

    # Serahkan autentikasi ke service layer (OOP — AdminAuthService)
    admin = auth_service.authenticate_user(email, password)

    if not admin:
        flash('Email atau password salah!', 'error')
        return redirect(url_for('admin_auth.login'))

    # Buat data session via service
    session_data = auth_service.create_session(admin)

    # Simpan ke Flask session
    session['admin_id']       = session_data['admin_id']
    session['admin_name']     = session_data['admin_name']
    session['admin_email']    = session_data['admin_email']
    session['admin_initials'] = session_data['admin_initials']
    session['role']           = session_data['role']

    flash(f"Selamat datang, {session_data['admin_name']}!", 'success')
    return redirect(url_for('admin_dashboard.dashboard'))


# ─────────────────────────────────────────────────────────────────────────────
# ROUTE: LOGOUT
# ─────────────────────────────────────────────────────────────────────────────

@admin_auth_bp.route('/logout')
@admin_required
def logout():
    """
    Admin logout — hapus semua session dan redirect ke halaman login admin.

    Menggunakan @admin_required sehingga hanya admin yang sudah login
    yang bisa mengakses endpoint ini. Jika belum login, otomatis diarahkan
    ke halaman login admin (bukan login pembeli).
    """
    admin_name = session.get('admin_name', 'Admin')

    # Beri kesempatan service untuk cleanup internal (jika ada)
    auth_service.destroy_session()

    # Hapus seluruh Flask session
    session.clear()

    flash(f'Anda telah logout. Sampai jumpa, {admin_name}!', 'success')
    return redirect(url_for('admin_auth.login'))


# ─────────────────────────────────────────────────────────────────────────────
# ROUTE: CEK STATUS SESSION (opsional, tanpa JS)
# ─────────────────────────────────────────────────────────────────────────────

@admin_auth_bp.route('/session-status')
@check_admin_session
def session_status():
    """
    Halaman sederhana (no-JS) untuk menampilkan status session admin.
    Berguna untuk debugging atau menampilkan info sesi saat ini.
    """
    admin_data = auth_service.get_admin_by_id(session.get('admin_id'))
    return render_template('admin_session_status.html', admin=admin_data)
