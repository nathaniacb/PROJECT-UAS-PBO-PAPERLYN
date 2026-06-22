import os
import sys
from flask import Blueprint, redirect, render_template, url_for, request, session, flash

ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)

from services.auth_service import AuthService

# 1. Inisialisasi Objek Blueprint
auth_bp = Blueprint('auth', __name__)
auth_service = AuthService()


#RUTE ORIENTASI PENGGUNA (FRONTEND NAVIGATION)
@auth_bp.route('/')
def home():
    return render_template('index.html', judul = "Halaman utama") 

#LOGIN PAGE USER
@auth_bp.route('/login_page_user')
def login_page_user():
    return render_template('login.html')

#REGISTER PAGE USER
@auth_bp.route('/register_page_user')
def register_page_user():
    return render_template('register.html')

@auth_bp.route('/login', methods=['POST'])
def login_user():
    identifier = request.form.get('identifier')
    password = request.form.get('password')

    success, user, message = auth_service.login_user(identifier, password)
    if success:
        session['user_id'] = user['user_id']
        session['nama'] = user['name']
        session['role'] = 'user'
        return redirect(url_for('auth.dashboard'))

    flash(message, 'error')
    return redirect(url_for('auth.login_page_user'))


@auth_bp.route('/register', methods=['POST'])
def register_user():
    var_nama = request.form.get('nama')
    var_username = request.form.get('username')
    var_email = request.form.get('email')
    var_pass = request.form.get('password')
    var_contact = request.form.get('contact')
    var_location = request.form.get('location')

    success, message = auth_service.register_user(
        var_nama,
        var_username,
        var_email,
        var_pass,
        var_contact,
        var_location,
    )

    flash(message, 'success' if success else 'error')
    return redirect(url_for('auth.login_page_user' if success else 'auth.register_page_user'))

#DASHBOARD 
@auth_bp.route('/dashboard')
def dashboard():
    if 'user_id' not in session:
        flash("Silakan login terlebih dahulu.", "error")
        return redirect(url_for('auth.login_page_user'))

    success, context, message = auth_service.get_dashboard_context(session['user_id'])
    if not success:
        flash(message, 'error')
        return redirect(url_for('auth.login_page_user'))

    return render_template('dashboard.html', **context)


#USER PROFILE MANAGEMENT
@auth_bp.route('/pengaturan_akun', methods=['GET'])
def pengaturan_akun():
    if 'user_id' not in session:
        flash("Silakan login terlebih dahulu.", "error")
        return redirect(url_for('auth.login_page_user'))

    success, user_profile, message = auth_service.get_user_profile(session['user_id'])
    if not success:
        flash(message, 'error')
        return redirect(url_for('auth.dashboard'))

    return render_template('pengaturan_akun.html', user=user_profile)


#UPDATE PROFILE AKUN
@auth_bp.route('/pengaturan_akun/update', methods=['POST'])
def update_pengaturan_akun():
    if 'user_id' not in session:
        return redirect(url_for('auth.login_page_user'))

    new_name = request.form.get('name')
    new_username = request.form.get('user_name')
    new_contact = request.form.get('contact')
    new_location = request.form.get('user_location')
    avatar_file = request.files.get('avatar')

    success, message = auth_service.update_user_profile(
        session['user_id'],
        new_name,
        new_username,
        new_contact,
        new_location,
        avatar_file,
    )

    flash(message, 'success' if success else 'error')
    return redirect(url_for('auth.pengaturan_akun'))

#TRANSAKSI: KERANJANG & CHECKOUT (TRANSACTION SYSTEM)

#KERANJANG
@auth_bp.route('/keranjang')
def keranjang():
    if 'user_id' not in session:
        flash("Silakan login terlebih dahulu.", "error")
        return redirect(url_for('auth.login_page_user'))

    success, cart_items, total, message = auth_service.get_cart_items(session['user_id'])
    if not success:
        flash(message, 'error')
        return redirect(url_for('auth.dashboard'))

    return render_template('keranjang.html', cart_items=cart_items, total=total)


@auth_bp.route('/cart/add/<int:id_buku>', methods=['POST'])
def add_to_cart(id_buku):
    if 'user_id' not in session:
        flash("Silakan login terlebih dahulu.", "error")
        return redirect(url_for('auth.login_page_user'))

    success, message = auth_service.add_to_cart(session['user_id'], id_buku)
    flash(message, 'success' if success else 'error')
    return redirect(request.referrer or url_for('auth.dashboard'))


@auth_bp.route('/cart/remove/<cart_id>', methods=['POST'])
def remove_from_cart(cart_id):
    if 'user_id' not in session:
        flash("Silakan login terlebih dahulu.", "error")
        return redirect(url_for('auth.login_page_user'))

    success, message = auth_service.remove_from_cart(session['user_id'], cart_id)
    flash(message, 'success' if success else 'error')
    return redirect(url_for('auth.keranjang'))


@auth_bp.route('/cart/update/<cart_id>', methods=['POST'])
def update_cart_quantity(cart_id):
    if 'user_id' not in session:
        flash("Silakan login terlebih dahulu.", "error")
        return redirect(url_for('auth.login_page_user'))

    action = request.form.get('action')
    success, message = auth_service.update_cart_quantity(session['user_id'], cart_id, action)
    flash(message, 'success' if success else 'error')
    return redirect(url_for('auth.keranjang'))

#CHECKOUT
@auth_bp.route('/checkout', methods=['POST'])
def checkout():
    if 'user_id' not in session:
        flash("Silakan login terlebih dahulu.", "error")
        return redirect(url_for('auth.login_page_user'))

    success, order_id, message = auth_service.checkout(session['user_id'])
    flash(message, 'success' if success else 'error')
    if success:
        return redirect(url_for('auth.invoice', order_id=order_id))
    return redirect(url_for('auth.keranjang'))


#RIWAYAT PEMBELIAN
@auth_bp.route('/history')
def history():
    if 'user_id' not in session:
        flash("Silakan login terlebih dahulu.", "error")
        return redirect(url_for('auth.login_page_user'))

    success, orders, message = auth_service.get_order_history(session['user_id'])
    if not success:
        flash(message, 'error')
        return redirect(url_for('auth.dashboard'))

    return render_template('history.html', orders=orders)


#MEMBUAT INVOICE
@auth_bp.route('/invoice/<string:order_id>')
def invoice(order_id):
    if 'user_id' not in session:
        flash("Silakan login terlebih dahulu.", "error")
        return redirect(url_for('auth.login_page_user'))

    success, order_data, ordered_books, message = auth_service.get_invoice(session['user_id'], order_id)
    if not success:
        flash(message, 'error')
        return redirect(url_for('auth.dashboard'))

    return render_template('invoice.html', order=order_data, items=ordered_books)


#CANCEL ORDER
@auth_bp.route('/order/cancel-confirm/<order_id>')
def cancel_order_confirm(order_id):
    """Halaman konfirmasi sebelum pesanan benar-benar dibatalkan."""
    if 'user_id' not in session:
        flash("Silakan login terlebih dahulu.", "error")
        return redirect(url_for('auth.login_page_user'))

    success, order_data, ordered_books, message = auth_service.get_invoice(session['user_id'], order_id)
    if not success:
        flash(message, 'error')
        return redirect(url_for('auth.history'))

    if order_data['status'] in ('cancelled', 'completed'):
        flash("Pesanan ini tidak dapat dibatalkan.", 'error')
        return redirect(url_for('auth.history'))

    return render_template('cancel_confirm.html', order=order_data, items=ordered_books)

@auth_bp.route('/order/cancel/<order_id>', methods=['POST'])
def cancel_order(order_id):
    if 'user_id' not in session:
        flash("Silakan login terlebih dahulu.", "error")
        return redirect(url_for('auth.login_page_user'))

    success, message = auth_service.cancel_order(session['user_id'], order_id)
    flash(message, 'success' if success else 'error')
    return redirect(url_for('auth.history'))

#BOOK RATING
@auth_bp.route('/rating')
def rating_page():
    if 'user_id' not in session:
        flash("Silakan login terlebih dahulu.", "error")
        return redirect(url_for('auth.login_page_user'))

    success, rated_books, message = auth_service.get_rating_page(session['user_id'])
    if not success:
        flash(message, 'error')
        return redirect(url_for('auth.dashboard'))

    return render_template('rating.html', rated_books=rated_books)


@auth_bp.route('/rate/<int:id_buku>', methods=['POST'])
def rate_book(id_buku):
    if 'user_id' not in session:
        flash("Silakan login terlebih dahulu.", "error")
        return redirect(url_for('auth.login_page_user'))

    score = int(request.form.get('rating') or 0)
    if score < 1 or score > 5:
        flash("Rating tidak valid.", "error")
        return redirect(request.referrer or url_for('auth.buku'))

    success, message = auth_service.rate_book(session['user_id'], id_buku, score)
    flash(message, 'success' if success else 'error')
    return redirect(request.referrer or url_for('auth.history'))


#KATALOG UMUM 
@auth_bp.route('/buku')
def buku():
    if 'user_id' not in session:
        flash("Silakan login terlebih dahulu.", "error")
        return redirect(url_for('auth.login_page_user'))

    search = request.args.get('search', '').strip()
    category_id = request.args.get('category', '').strip()

    success, books, categories, cart_count, message = auth_service.get_books_catalog(
        session['user_id'], search, category_id
    )
    if not success:
        flash(message, 'error')
        books, categories, cart_count = [], [], 0

    return render_template('buku.html', daftar_buku=books, categories=categories, cart_count=cart_count)


#LOGOUT
@auth_bp.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('auth.login_page_user'))