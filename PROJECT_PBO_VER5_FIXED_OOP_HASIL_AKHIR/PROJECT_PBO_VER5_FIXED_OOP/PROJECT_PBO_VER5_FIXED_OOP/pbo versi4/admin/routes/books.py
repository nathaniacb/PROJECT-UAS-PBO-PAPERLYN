"""
admin/routes/books.py

Admin Books Management Routes.
Semua route menggunakan decorator dari admin/decorators.py.

PERBAIKAN BUG REDIRECT:
  - Semua @admin_required & @check_admin_session dari admin/decorators.py
    sudah dipastikan redirect ke 'admin_auth.login' (login ADMIN),
    BUKAN ke 'auth.login_page_user' (login pembeli).

NO-JAVASCRIPT POLICY:
  - Konfirmasi Delete  : halaman perantara /delete-confirm/<id> (GET form POST)
  - Konfirmasi Edit    : halaman perantara /edit-confirm/<id>   (POST form POST)
  - Tidak ada confirm(), alert(), atau JS lain di file ini.
"""

from flask import Blueprint, render_template, request, redirect, url_for, session, flash
from models.database import get_db_connection
from admin.decorators import admin_required, check_admin_session

admin_books_bp = Blueprint(
    'admin_books', __name__,
    url_prefix='/admin/books',
    template_folder='../templates',
)


# ═══════════════════════════════════════════════════════════════════════════════
# LIST BUKU
# ═══════════════════════════════════════════════════════════════════════════════

@admin_books_bp.route('/list')
@admin_required
def list_books():
    """Tampilkan semua buku dalam tabel katalog admin.

    Mendukung pencarian via query string ?search=... (diproses di backend,
    bukan dengan JavaScript) agar konsisten dengan kebijakan NO-JAVASCRIPT.
    """
    db = get_db_connection()
    cursor = db.cursor(dictionary=True)
    try:
        search = request.args.get('search', '').strip()
        if search:
            like_pattern = f"%{search}%"
            cursor.execute("""
                SELECT b.id_buku, b.judul_buku, b.penulis, b.penerbit,
                       b.tahun_terbit, b.stok, b.harga, b.gambar,
                       k.nama_kategori, b.id_kategori
                FROM buku b
                LEFT JOIN kategori k ON b.id_kategori = k.id_kategori
                WHERE b.judul_buku LIKE %s OR b.penulis LIKE %s
                ORDER BY b.judul_buku ASC
            """, (like_pattern, like_pattern))
        else:
            cursor.execute("""
                SELECT b.id_buku, b.judul_buku, b.penulis, b.penerbit,
                       b.tahun_terbit, b.stok, b.harga, b.gambar,
                       k.nama_kategori, b.id_kategori
                FROM buku b
                LEFT JOIN kategori k ON b.id_kategori = k.id_kategori
                ORDER BY b.judul_buku ASC
            """)
        books = cursor.fetchall()
        return render_template('books/list.html', books=books, search=search)
    except Exception as e:
        print(f"List Books Error: {e}")
        flash('Terjadi kesalahan saat memuat daftar buku.', 'error')
        return render_template('books/list.html', books=[], search='')
    finally:
        cursor.close()
        db.close()


# ═══════════════════════════════════════════════════════════════════════════════
# CREATE BUKU
# ═══════════════════════════════════════════════════════════════════════════════

@admin_books_bp.route('/create', methods=['GET', 'POST'])
@admin_required
def create_book():
    """Form tambah buku baru."""
    db = get_db_connection()
    cursor = db.cursor(dictionary=True)
    try:
        if request.method == 'GET':
            cursor.execute("SELECT id_kategori, nama_kategori FROM kategori ORDER BY nama_kategori")
            categories = cursor.fetchall()
            return render_template('books/create.html', categories=categories)

        # POST — proses insert
        judul_buku  = request.form.get('judul_buku', '').strip()
        id_kategori = request.form.get('id_kategori')
        penulis     = request.form.get('penulis', '').strip()
        penerbit    = request.form.get('penerbit', '').strip()
        tahun_terbit = request.form.get('tahun_terbit')
        stok        = request.form.get('stok', 0)
        harga       = request.form.get('harga', 0)
        gambar      = request.form.get('gambar', '').strip()

        if not judul_buku or not penulis or not id_kategori:
            flash('Judul, Penulis, dan Kategori harus diisi!', 'error')
            cursor.execute("SELECT id_kategori, nama_kategori FROM kategori ORDER BY nama_kategori")
            categories = cursor.fetchall()
            return render_template('books/create.html', categories=categories)

        cursor.execute("""
            INSERT INTO buku (id_kategori, judul_buku, penulis, penerbit, tahun_terbit, stok, harga, gambar)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
        """, (id_kategori, judul_buku, penulis, penerbit, tahun_terbit, stok, harga, gambar))
        db.commit()

        flash(f'Buku "{judul_buku}" berhasil ditambahkan!', 'success')
        return redirect(url_for('admin_books.list_books'))

    except Exception as e:
        print(f"Create Book Error: {e}")
        db.rollback()
        flash('Terjadi kesalahan saat menambahkan buku.', 'error')
        cursor.execute("SELECT id_kategori, nama_kategori FROM kategori ORDER BY nama_kategori")
        categories = cursor.fetchall()
        return render_template('books/create.html', categories=categories)
    finally:
        cursor.close()
        db.close()


# ═══════════════════════════════════════════════════════════════════════════════
# EDIT BUKU — Form
# ═══════════════════════════════════════════════════════════════════════════════

@admin_books_bp.route('/edit/<int:id_buku>', methods=['GET', 'POST'])
@admin_required
def edit_book(id_buku):
    """
    Form edit buku.
    POST dari form ini diarahkan ke /edit-confirm/<id> untuk konfirmasi
    berbasis backend (NO-JS).
    """
    db = get_db_connection()
    cursor = db.cursor(dictionary=True)
    try:
        if request.method == 'GET':
            cursor.execute("SELECT * FROM buku WHERE id_buku = %s", (id_buku,))
            book = cursor.fetchone()
            if not book:
                flash('Buku tidak ditemukan!', 'error')
                return redirect(url_for('admin_books.list_books'))
            cursor.execute("SELECT id_kategori, nama_kategori FROM kategori ORDER BY nama_kategori")
            categories = cursor.fetchall()
            return render_template('books/edit.html', book=book, categories=categories)

        # POST langsung simpan (dari edit_confirm yang sudah dikonfirmasi)
        judul_buku   = request.form.get('judul_buku', '').strip()
        id_kategori  = request.form.get('id_kategori')
        penulis      = request.form.get('penulis', '').strip()
        penerbit     = request.form.get('penerbit', '').strip()
        tahun_terbit = request.form.get('tahun_terbit')
        stok         = request.form.get('stok', 0)
        harga        = request.form.get('harga', 0)
        gambar       = request.form.get('gambar', '').strip()

        if not judul_buku or not penulis or not id_kategori:
            flash('Judul, Penulis, dan Kategori harus diisi!', 'error')
            cursor.execute("SELECT * FROM buku WHERE id_buku = %s", (id_buku,))
            book = cursor.fetchone()
            cursor.execute("SELECT id_kategori, nama_kategori FROM kategori ORDER BY nama_kategori")
            categories = cursor.fetchall()
            return render_template('books/edit.html', book=book, categories=categories)

        cursor.execute("""
            UPDATE buku
            SET id_kategori=%s, judul_buku=%s, penulis=%s, penerbit=%s,
                tahun_terbit=%s, stok=%s, harga=%s, gambar=%s
            WHERE id_buku=%s
        """, (id_kategori, judul_buku, penulis, penerbit, tahun_terbit, stok, harga, gambar, id_buku))
        db.commit()

        flash(f'Buku "{judul_buku}" berhasil diperbarui!', 'success')
        return redirect(url_for('admin_books.list_books'))

    except Exception as e:
        print(f"Edit Book Error: {e}")
        db.rollback()
        flash('Terjadi kesalahan saat mengubah buku.', 'error')
        cursor.execute("SELECT * FROM buku WHERE id_buku = %s", (id_buku,))
        book = cursor.fetchone()
        cursor.execute("SELECT id_kategori, nama_kategori FROM kategori ORDER BY nama_kategori")
        categories = cursor.fetchall()
        return render_template('books/edit.html', book=book, categories=categories)
    finally:
        cursor.close()
        db.close()


# ═══════════════════════════════════════════════════════════════════════════════
# EDIT CONFIRM — Halaman konfirmasi perantara (NO-JS)
# ═══════════════════════════════════════════════════════════════════════════════

@admin_books_bp.route('/edit-confirm/<int:id_buku>', methods=['POST'])
@admin_required
def edit_book_confirm(id_buku):
    """
    Halaman konfirmasi edit (backend pattern, NO-JS).
    Menerima data form dari edit_book, tampilkan preview lama vs baru,
    lalu user klik tombol "Simpan Perubahan" untuk eksekusi final.
    """
    db = get_db_connection()
    cursor = db.cursor(dictionary=True)
    try:
        cursor.execute("SELECT * FROM buku WHERE id_buku = %s", (id_buku,))
        book = cursor.fetchone()
        if not book:
            flash('Buku tidak ditemukan!', 'error')
            return redirect(url_for('admin_books.list_books'))

        form_data = {
            'id_buku':     id_buku,
            'judul_buku':  request.form.get('judul_buku', '').strip(),
            'id_kategori': request.form.get('id_kategori'),
            'penulis':     request.form.get('penulis', '').strip(),
            'penerbit':    request.form.get('penerbit', '').strip(),
            'tahun_terbit': request.form.get('tahun_terbit'),
            'stok':        request.form.get('stok', 0),
            'harga':       request.form.get('harga', 0),
            'gambar':      request.form.get('gambar', '').strip(),
        }

        cursor.execute("SELECT id_kategori, nama_kategori FROM kategori ORDER BY nama_kategori")
        categories = {cat['id_kategori']: cat['nama_kategori'] for cat in cursor.fetchall()}

        return render_template('books/edit_confirm.html',
                               book=book, form_data=form_data, categories=categories)
    except Exception as e:
        print(f"Edit Confirm Error: {e}")
        flash('Terjadi kesalahan saat memproses konfirmasi.', 'error')
        return redirect(url_for('admin_books.list_books'))
    finally:
        cursor.close()
        db.close()


# ═══════════════════════════════════════════════════════════════════════════════
# TAMBAH STOK
# ═══════════════════════════════════════════════════════════════════════════════

@admin_books_bp.route('/add-stock', methods=['GET', 'POST'])
@admin_required
def add_stock():
    """Form tambah stok buku.

    GET dengan ?id_buku=... menampilkan stok saat ini buku terpilih
    (diproses di backend, bukan JavaScript) agar konsisten dengan
    kebijakan NO-JAVASCRIPT.
    """
    db = get_db_connection()
    cursor = db.cursor(dictionary=True)
    try:
        if request.method == 'GET':
            cursor.execute("SELECT id_buku, judul_buku, stok FROM buku ORDER BY judul_buku ASC")
            books = cursor.fetchall()

            selected_book = None
            selected_id = request.args.get('id_buku')
            if selected_id:
                for b in books:
                    if str(b['id_buku']) == str(selected_id):
                        selected_book = b
                        break

            return render_template('books/add_stock.html', books=books, selected_book=selected_book)

        id_buku     = request.form.get('id_buku')
        stok_tambah = request.form.get('stok_tambah', 0)

        if not id_buku or not stok_tambah:
            flash('Buku dan jumlah stok harus diisi!', 'error')
            cursor.execute("SELECT id_buku, judul_buku, stok FROM buku ORDER BY judul_buku ASC")
            books = cursor.fetchall()
            selected_book = next((b for b in books if str(b['id_buku']) == str(id_buku)), None)
            return render_template('books/add_stock.html', books=books, selected_book=selected_book)

        try:
            stok_tambah = int(stok_tambah)
            if stok_tambah <= 0:
                raise ValueError
        except ValueError:
            flash('Jumlah stok harus berupa angka positif!', 'error')
            cursor.execute("SELECT id_buku, judul_buku, stok FROM buku ORDER BY judul_buku ASC")
            books = cursor.fetchall()
            selected_book = next((b for b in books if str(b['id_buku']) == str(id_buku)), None)
            return render_template('books/add_stock.html', books=books, selected_book=selected_book)

        cursor.execute("SELECT * FROM buku WHERE id_buku = %s", (id_buku,))
        book = cursor.fetchone()
        if not book:
            flash('Buku tidak ditemukan!', 'error')
            cursor.execute("SELECT id_buku, judul_buku, stok FROM buku ORDER BY judul_buku ASC")
            return render_template('books/add_stock.html', books=cursor.fetchall(), selected_book=None)

        stok_baru = book['stok'] + stok_tambah
        cursor.execute("UPDATE buku SET stok = %s WHERE id_buku = %s", (stok_baru, id_buku))
        db.commit()

        flash(f'Stok "{book["judul_buku"]}" berhasil ditambah {stok_tambah} unit (Total: {stok_baru})', 'success')
        return redirect(url_for('admin_books.list_books'))

    except Exception as e:
        print(f"Add Stock Error: {e}")
        db.rollback()
        flash('Terjadi kesalahan saat menambah stok.', 'error')
        cursor.execute("SELECT id_buku, judul_buku, stok FROM buku ORDER BY judul_buku ASC")
        return render_template('books/add_stock.html', books=cursor.fetchall(), selected_book=None)
    finally:
        cursor.close()
        db.close()


# ═══════════════════════════════════════════════════════════════════════════════
# DELETE — Halaman pilih buku
# ═══════════════════════════════════════════════════════════════════════════════

@admin_books_bp.route('/delete', methods=['GET', 'POST'])
@admin_required
def delete_books():
    """
    Halaman pilih buku untuk dihapus.
    POST men-redirect ke halaman konfirmasi — tidak langsung delete (NO-JS).
    """
    db = get_db_connection()
    cursor = db.cursor(dictionary=True)
    try:
        if request.method == 'GET':
            cursor.execute("""
                SELECT id_buku, judul_buku, penulis, stok, harga
                FROM buku ORDER BY judul_buku ASC
            """)
            books = cursor.fetchall()
            return render_template('books/delete.html', books=books)

        id_buku = request.form.get('id_buku')
        if not id_buku:
            flash('Silakan pilih buku untuk dihapus!', 'error')
            cursor.execute("SELECT id_buku, judul_buku, penulis, stok, harga FROM buku ORDER BY judul_buku ASC")
            return render_template('books/delete.html', books=cursor.fetchall())

        # Redirect ke halaman konfirmasi (backend confirmation, NO-JS)
        return redirect(url_for('admin_books.delete_book_confirm', id_buku=id_buku))

    except Exception as e:
        print(f"Delete Books Error: {e}")
        flash('Terjadi kesalahan.', 'error')
        cursor.execute("SELECT id_buku, judul_buku, penulis, stok, harga FROM buku ORDER BY judul_buku ASC")
        return render_template('books/delete.html', books=cursor.fetchall())
    finally:
        cursor.close()
        db.close()


# ═══════════════════════════════════════════════════════════════════════════════
# DELETE CONFIRM — Halaman konfirmasi perantara (NO-JS)
# ═══════════════════════════════════════════════════════════════════════════════

@admin_books_bp.route('/delete-confirm/<int:id_buku>')
@admin_required
def delete_book_confirm(id_buku):
    """
    Halaman konfirmasi hapus buku (backend pattern, NO-JS).
    Menampilkan info buku yang akan dihapus. User harus klik tombol
    "Ya, Hapus" yang men-submit form POST ke delete-execute.
    """
    db = get_db_connection()
    cursor = db.cursor(dictionary=True)
    try:
        cursor.execute("SELECT * FROM buku WHERE id_buku = %s", (id_buku,))
        book = cursor.fetchone()
        if not book:
            flash('Buku tidak ditemukan!', 'error')
            return redirect(url_for('admin_books.list_books'))
        return render_template('books/delete_confirm.html', book=book)
    except Exception as e:
        print(f"Delete Confirm Error: {e}")
        flash('Terjadi kesalahan.', 'error')
        return redirect(url_for('admin_books.list_books'))
    finally:
        cursor.close()
        db.close()


# ═══════════════════════════════════════════════════════════════════════════════
# DELETE EXECUTE — Eksekusi hapus setelah konfirmasi (NO-JS)
# ═══════════════════════════════════════════════════════════════════════════════

@admin_books_bp.route('/delete-execute/<int:id_buku>', methods=['POST'])
@check_admin_session
def delete_book_execute(id_buku):
    """
    Eksekusi hapus buku setelah dikonfirmasi di halaman delete_confirm.
    Hanya menerima POST (form action dari delete_confirm.html).
    Menggunakan @check_admin_session (lebih ketat) untuk operasi destruktif.
    """
    db = get_db_connection()
    cursor = db.cursor(dictionary=True)
    try:
        cursor.execute("SELECT * FROM buku WHERE id_buku = %s", (id_buku,))
        book = cursor.fetchone()
        if not book:
            flash('Buku tidak ditemukan!', 'error')
            return redirect(url_for('admin_books.list_books'))

        cursor.execute("DELETE FROM buku WHERE id_buku = %s", (id_buku,))
        db.commit()

        flash(f'Buku "{book["judul_buku"]}" berhasil dihapus!', 'success')
        return redirect(url_for('admin_books.list_books'))

    except Exception as e:
        print(f"Delete Execute Error: {e}")
        db.rollback()
        flash('Terjadi kesalahan saat menghapus buku.', 'error')
        return redirect(url_for('admin_books.list_books'))
    finally:
        cursor.close()
        db.close()
