import os
import secrets
from flask import Flask, redirect, url_for
from routes.auth import auth_bp
from admin.auth import admin_auth_bp
from admin.routes.dashboard import admin_dashboard_bp
from admin.routes.books import admin_books_bp
from admin.routes.transactions import admin_transactions_bp

#objek Flask
app = Flask(__name__)

# Blueprint pembeli/user (halaman utama, login, katalog, keranjang, dst.)
app.register_blueprint(auth_bp)

# Blueprint admin (login, dashboard, manajemen buku, transaksi, laporan)
app.register_blueprint(admin_auth_bp)
app.register_blueprint(admin_dashboard_bp)
app.register_blueprint(admin_books_bp)
app.register_blueprint(admin_transactions_bp)

@app.route('/admin/login')
def admin_login():
    return redirect(url_for('admin_auth.login'))

app.secret_key = os.environ.get('SECRET_KEY', 'ganti-dengan-string-rahasia-tetap-anda')
#app.secret_key = secrets.token_hex(16)

#menjalankan aplikasi
if __name__ == '__main__':
    app.run(debug=True)