import os
import uuid
import traceback
from werkzeug.security import check_password_hash, generate_password_hash
from models.database import get_db_connection

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
UPLOAD_AVATAR_FOLDER = os.path.join(BASE_DIR, 'static', 'avatars')
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif'}

if not os.path.exists(UPLOAD_AVATAR_FOLDER):
    os.makedirs(UPLOAD_AVATAR_FOLDER)


class AuthService:
    def _get_db(self):
        return get_db_connection()

    @staticmethod
    def _allowed_file(filename):
        return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

    @staticmethod
    def _table_exists(cursor, table_name):
        try:
            cursor.execute("SHOW TABLES LIKE %s", (table_name,))
            result = cursor.fetchone()
            cursor.fetchall()
            return result is not None
        except Exception:
            return False

    @staticmethod
    def _safe_count(cursor, table_name, where_clause="", params=()):
        try:
            sql = f"SELECT COUNT(*) AS total FROM {table_name} {where_clause}"
            cursor.execute(sql, params)
            result = cursor.fetchone()
            return result['total'] if result and 'total' in result else 0
        except Exception:
            return 0

    def login_user(self, identifier, password):
        try:
            db = self._get_db()
            cursor = db.cursor(dictionary=True)
        except Exception as e:
            print(f"[db] connection error in login_user: {e}")
            return False, None, "Koneksi database gagal. Silakan cek konfigurasi."

        try:
            query = "SELECT * FROM users WHERE email = %s OR user_name = %s"
            cursor.execute(query, (identifier, identifier))
            user = cursor.fetchone()

            if user and check_password_hash(user['password'], password):
                return True, user, None

            return False, None, "Username/Email atau password salah."
        except Exception as e:
            print(f"Login Error: {e}")
            return False, None, "Terjadi kesalahan pada sistem."
        finally:
            cursor.close()
            db.close()

    def register_user(self, name, username, email, password, contact, location):
        generated_id = f"USR-{uuid.uuid4().hex[:12].upper()}"
        hashed_pw = generate_password_hash(password)

        try:
            db = self._get_db()
            cursor = db.cursor()
        except Exception as e:
            print(f"[db] connection error in register_user: {e}")
            return False, "Koneksi database gagal. Silakan cek konfigurasi."

        try:
            query = """
                INSERT INTO users (user_id, name, user_name, email, contact, password, user_location)
                VALUES (%s, %s, %s, %s, %s, %s, %s)
            """
            cursor.execute(query, (
                generated_id,
                name,
                username,
                email,
                contact,
                hashed_pw,
                location,
            ))
            db.commit()
            return True, "Registrasi berhasil! Silakan login."
        except Exception as e:
            print(f"Register Error: {e}")
            db.rollback()
            return False, "Registrasi gagal. Username atau Email mungkin sudah terdaftar."
        finally:
            cursor.close()
            db.close()

    def get_dashboard_context(self, user_id):
        try:
            db = self._get_db()
            cursor = db.cursor(dictionary=True)
        except Exception as e:
            print(f"[db] connection error in get_dashboard_context: {e}")
            return False, None, "Koneksi database gagal."

        try:
            cursor.execute("SELECT COUNT(*) AS book_count FROM buku")
            book_count = cursor.fetchone()['book_count'] or 0

            orders_count = 0
            if self._table_exists(cursor, 'orders'):
                orders_count = self._safe_count(cursor, 'orders', 'WHERE user_id = %s', (user_id,))

            cart_count = 0
            if self._table_exists(cursor, 'cart'):
                cursor.execute(
                    "SELECT COALESCE(SUM(quantity), 0) AS total_items FROM cart WHERE user_id = %s",
                    (user_id,),
                )
                cart_count = cursor.fetchone()['total_items'] or 0

            cursor.execute(
                """
                SELECT k.id_kategori, k.nama_kategori, COUNT(b.id_buku) AS count
                FROM kategori k
                LEFT JOIN buku b ON k.id_kategori = b.id_kategori
                GROUP BY k.id_kategori
                ORDER BY k.nama_kategori ASC
                """
            )
            categories = cursor.fetchall()

            if self._table_exists(cursor, 'ratings'):
                cursor.execute(
                    """
                    SELECT b.*, k.nama_kategori, COALESCE(AVG(r.score), 0) AS avg_rating
                    FROM buku b
                    LEFT JOIN kategori k ON b.id_kategori = k.id_kategori
                    LEFT JOIN ratings r ON b.id_buku = r.id_buku
                    GROUP BY b.id_buku
                    ORDER BY b.id_buku DESC
                    LIMIT 8
                    """
                )
            else:
                cursor.execute(
                    """
                    SELECT b.*, k.nama_kategori, 0 AS avg_rating
                    FROM buku b
                    LEFT JOIN kategori k ON b.id_kategori = k.id_kategori
                    ORDER BY b.id_buku DESC
                    LIMIT 6
                    """
                )
            top_books = cursor.fetchall()

            return True, {
                'book_count': book_count,
                'orders_count': orders_count,
                'cart_count': cart_count,
                'categories': categories,
                'top_books': top_books,
            }, None
        except Exception as e:
            traceback.print_exc()
            print(f"Dashboard Error: {e}")
            return False, None, "Gagal memuat dashboard."
        finally:
            cursor.close()
            db.close()

    def get_user_profile(self, user_id):
        try:
            db = self._get_db()
            cursor = db.cursor(dictionary=True)
        except Exception as e:
            print(f"[db] connection error in get_user_profile: {e}")
            return False, None, "Koneksi database gagal."

        try:
            cursor.execute("SELECT * FROM users WHERE user_id = %s", (user_id,))
            user_profile = cursor.fetchone()
            if not user_profile:
                return False, None, "Data pengguna tidak ditemukan."
            return True, user_profile, None
        except Exception as e:
            print(f"Error Profil: {e}")
            return False, None, "Gagal memuat halaman pengaturan."
        finally:
            cursor.close()
            db.close()

    def update_user_profile(self, user_id, name, username, contact, location, avatar_file):
        try:
            db = self._get_db()
            cursor = db.cursor(dictionary=True)
        except Exception as e:
            print(f"[db] connection error in update_user_profile: {e}")
            return False, "Koneksi database gagal."

        try:
            cursor.execute(
                "SELECT user_id FROM users WHERE user_name = %s AND user_id != %s",
                (username, user_id),
            )
            if cursor.fetchone():
                return False, "Username tersebut sudah digunakan oleh akun lain!"

            if avatar_file and avatar_file.filename != '':
                if self._allowed_file(avatar_file.filename):
                    filename = f"{user_id}.png"
                    filepath = os.path.join(UPLOAD_AVATAR_FOLDER, filename)
                    avatar_file.save(filepath)
                else:
                    return False, "Format foto tidak didukung. Gunakan JPG, JPEG, PNG, atau GIF."

            query = """
                UPDATE users
                SET name = %s, user_name = %s, contact = %s, user_location = %s
                WHERE user_id = %s
            """
            cursor.execute(query, (name, username, contact, location, user_id))
            db.commit()
            return True, "Pengaturan akun berhasil diperbarui!"
        except Exception as e:
            db.rollback()
            print(f"Update Profil Error: {e}")
            return False, "Gagal memperbarui pengaturan akun."
        finally:
            cursor.close()
            db.close()

    def get_cart_items(self, user_id):
        try:
            db = self._get_db()
            cursor = db.cursor(dictionary=True)
        except Exception as e:
            print(f"[db] connection error in get_cart_items: {e}")
            return False, None, 0, "Koneksi database gagal."

        try:
            cursor.execute(
                """
                SELECT c.cart_id, c.quantity, b.id_buku, b.judul_buku, b.harga, (c.quantity * b.harga) AS subtotal
                FROM cart c
                JOIN buku b ON c.id_buku = b.id_buku
                WHERE c.user_id = %s
                """,
                (user_id,),
            )
            cart_items = cursor.fetchall()
            total = sum(item['subtotal'] for item in cart_items) if cart_items else 0
            return True, cart_items, total, None
        except Exception as e:
            print(f"Keranjang Error: {e}")
            return False, None, 0, "Gagal memuat keranjang."
        finally:
            cursor.close()
            db.close()

    def add_to_cart(self, user_id, id_buku):
        try:
            db = self._get_db()
            cursor = db.cursor(dictionary=True)
        except Exception as e:
            print(f"[db] connection error in add_to_cart: {e}")
            return False, "Koneksi database gagal."

        try:
            cursor.execute("SELECT stok, harga FROM buku WHERE id_buku = %s", (id_buku,))
            book = cursor.fetchone()
            if not book or book['stok'] <= 0:
                return False, "Buku tidak tersedia atau stok habis."

            cursor.execute(
                "SELECT cart_id, quantity FROM cart WHERE user_id = %s AND id_buku = %s",
                (user_id, id_buku),
            )
            item = cursor.fetchone()

            if item:
                cursor.execute(
                    "UPDATE cart SET quantity = quantity + 1 WHERE cart_id = %s",
                    (item['cart_id'],),
                )
            else:
                cart_id = f"CRT-{uuid.uuid4().hex[:12].upper()}"
                cursor.execute(
                    "INSERT INTO cart (cart_id, user_id, id_buku, quantity) VALUES (%s, %s, %s, %s)",
                    (cart_id, user_id, id_buku, 1),
                )

            db.commit()
            return True, "Buku berhasil ditambahkan ke keranjang."
        except Exception as e:
            db.rollback()
            print(f"Add To Cart Error: {e}")
            return False, "Gagal menambahkan buku ke keranjang."
        finally:
            cursor.close()
            db.close()

    def remove_from_cart(self, user_id, cart_id):
        try:
            db = self._get_db()
            cursor = db.cursor()
        except Exception as e:
            print(f"[db] connection error in remove_from_cart: {e}")
            return False, "Koneksi database gagal."

        try:
            cursor.execute(
                "DELETE FROM cart WHERE cart_id = %s AND user_id = %s",
                (cart_id, user_id),
            )
            db.commit()
            return True, "Item berhasil dihapus dari keranjang."
        except Exception as e:
            db.rollback()
            print(f"Remove From Cart Error: {e}")
            return False, "Gagal menghapus item dari keranjang."
        finally:
            cursor.close()
            db.close()

    def update_cart_quantity(self, user_id, cart_id, action):
        try:
            db = self._get_db()
            cursor = db.cursor(dictionary=True)
        except Exception as e:
            print(f"[db] connection error in update_cart_quantity: {e}")
            return False, "Koneksi database gagal."

        try:
            cursor.execute(
                "SELECT c.quantity, c.id_buku, b.stok "
                "FROM cart c JOIN buku b ON c.id_buku = b.id_buku "
                "WHERE c.cart_id = %s AND c.user_id = %s",
                (cart_id, user_id),
            )
            item = cursor.fetchone()
            if not item:
                return False, "Item keranjang tidak ditemukan."

            new_qty = item['quantity']
            if action == 'increase':
                if new_qty + 1 > item['stok']:
                    return False, "Jumlah melebihi stok yang tersedia."
                new_qty += 1
            elif action == 'decrease':
                new_qty -= 1

            if new_qty <= 0:
                cursor.execute(
                    "DELETE FROM cart WHERE cart_id = %s AND user_id = %s",
                    (cart_id, user_id),
                )
                message = "Item dihapus dari keranjang."
            else:
                cursor.execute(
                    "UPDATE cart SET quantity = %s WHERE cart_id = %s AND user_id = %s",
                    (new_qty, cart_id, user_id),
                )
                message = "Jumlah berhasil diperbarui."

            db.commit()
            return True, message
        except Exception as e:
            db.rollback()
            print(f"Update Cart Quantity Error: {e}")
            return False, "Gagal memperbarui jumlah barang."
        finally:
            cursor.close()
            db.close()

    def checkout(self, user_id):
        try:
            db = self._get_db()
            cursor = db.cursor(dictionary=True)
        except Exception as e:
            print(f"[db] connection error in checkout: {e}")
            return False, None, "Koneksi database gagal."

        try:
            cursor.execute(
                "SELECT c.id_buku, c.quantity, b.judul_buku, b.harga, b.stok "
                "FROM cart c JOIN buku b ON c.id_buku = b.id_buku WHERE c.user_id = %s",
                (user_id,),
            )
            cart_items = cursor.fetchall()

            if not cart_items:
                return False, None, "Keranjang kosong."

            for item in cart_items:
                if item['quantity'] > item['stok']:
                    return False, None, f"Stok tidak cukup untuk {item['judul_buku']}."

            total = sum(item['harga'] * item['quantity'] for item in cart_items)
            order_id = f"ORD-{uuid.uuid4().hex[:12].upper()}"

            cursor.execute(
                "INSERT INTO orders (order_id, user_id, total_amount, status) VALUES (%s, %s, %s, %s)",
                (order_id, user_id, total, 'pending'),
            )

            for item in cart_items:
                subtotal = item['harga'] * item['quantity']
                cursor.execute(
                    "INSERT INTO order_items (order_id, id_buku, quantity, unit_price, subtotal) VALUES (%s, %s, %s, %s, %s)",
                    (order_id, item['id_buku'], item['quantity'], item['harga'], subtotal),
                )
                cursor.execute(
                    "UPDATE buku SET stok = stok - %s WHERE id_buku = %s",
                    (item['quantity'], item['id_buku']),
                )

            cursor.execute("DELETE FROM cart WHERE user_id = %s", (user_id,))
            db.commit()
            return True, order_id, "Checkout berhasil. Pesanan Anda telah dibuat."
        except Exception as e:
            db.rollback()
            print(f"Checkout Error: {e}")
            return False, None, "Gagal melakukan checkout."
        finally:
            cursor.close()
            db.close()

    def get_order_history(self, user_id):
        try:
            db = self._get_db()
            cursor = db.cursor(dictionary=True, buffered=True)
        except Exception as e:
            print(f"[db] connection error in get_order_history: {e}")
            return False, None, "Koneksi database gagal."

        try:
            cursor.execute(
                "SELECT * FROM orders WHERE user_id = %s ORDER BY created_at DESC",
                (user_id,),
            )
            raw_orders = cursor.fetchall()

            orders = []
            for order in raw_orders:
                cursor.execute(
                    """
                    SELECT oi.*, b.judul_buku
                    FROM order_items oi
                    JOIN buku b ON oi.id_buku = b.id_buku
                    WHERE oi.order_id = %s
                    """,
                    (order['order_id'],),
                )
                items = cursor.fetchall()
                order['order_items'] = items
                orders.append(order)

            return True, orders, None
        except Exception as e:
            print(f"History Error: {e}")
            return False, None, "Gagal memuat riwayat pembelian."
        finally:
            cursor.close()
            db.close()

    def get_invoice(self, user_id, order_id):
        try:
            db = self._get_db()
            cursor = db.cursor(dictionary=True)
        except Exception as e:
            print(f"[db] connection error in get_invoice: {e}")
            return False, None, None, "Koneksi database gagal."

        try:
            cursor.execute(
                "SELECT * FROM orders WHERE order_id = %s AND user_id = %s",
                (order_id, user_id),
            )
            order_data = cursor.fetchone()
            if not order_data:
                return False, None, None, "Data invoice tidak ditemukan atau Anda tidak memiliki akses."

            cursor.execute(
                """
                SELECT oi.*, b.judul_buku, k.nama_kategori
                FROM order_items oi
                LEFT JOIN buku b ON oi.id_buku = b.id_buku
                LEFT JOIN kategori k ON b.id_kategori = k.id_kategori
                WHERE oi.order_id = %s
                """,
                (order_id,),
            )
            ordered_books = cursor.fetchall()
            return True, order_data, ordered_books, None
        except Exception as e:
            print(f"Error Invoice: {e}")
            return False, None, None, "Gagal memuat rincian invoice."
        finally:
            cursor.close()
            db.close()

    def cancel_order(self, user_id, order_id):
        try:
            db = self._get_db()
            cursor = db.cursor(dictionary=True)
        except Exception as e:
            print(f"[db] connection error in cancel_order: {e}")
            return False, "Koneksi database gagal."

        try:
            cursor.execute(
                "SELECT * FROM orders WHERE order_id = %s AND user_id = %s",
                (order_id, user_id),
            )
            order = cursor.fetchone()
            if not order:
                return False, "Pesanan tidak ditemukan."

            if order['status'] in ('cancelled', 'completed'):
                return False, "Pesanan tidak dapat dibatalkan."

            cursor.execute(
                "SELECT id_buku, quantity FROM order_items WHERE order_id = %s",
                (order_id,),
            )
            items = cursor.fetchall()

            for item in items:
                if item['id_buku'] is not None:
                    cursor.execute(
                        "UPDATE buku SET stok = stok + %s WHERE id_buku = %s",
                        (item['quantity'], item['id_buku']),
                    )

            cursor.execute(
                "UPDATE orders SET status = 'cancelled' WHERE order_id = %s",
                (order_id,),
            )
            db.commit()
            return True, "Pesanan berhasil dibatalkan dan stok telah dikembalikan."
        except Exception as e:
            db.rollback()
            print(f"Cancel Order Error: {e}")
            return False, "Gagal membatalkan pesanan."
        finally:
            cursor.close()
            db.close()

    def get_rating_page(self, user_id):
        try:
            db = self._get_db()
            cursor = db.cursor(dictionary=True, buffered=True)
        except Exception as e:
            print(f"[db] connection error in get_rating_page: {e}")
            return False, None, "Koneksi database gagal."

        try:
            cursor.execute(
                """
                SELECT DISTINCT
                    b.id_buku,
                    b.judul_buku,
                    b.penulis,
                    r.score AS my_rating
                FROM orders o
                JOIN order_items oi ON o.order_id = oi.order_id
                JOIN buku b ON oi.id_buku = b.id_buku
                LEFT JOIN ratings r ON r.id_buku = b.id_buku AND r.user_id = o.user_id
                WHERE o.user_id = %s AND o.status = 'completed'
                ORDER BY b.judul_buku ASC
                """,
                (user_id,),
            )
            rated_books = cursor.fetchall()
            return True, rated_books, None
        except Exception as e:
            print(f"Rating Page Error: {e}")
            return False, None, "Gagal memuat halaman penilaian."
        finally:
            cursor.close()
            db.close()

    def rate_book(self, user_id, id_buku, score):
        try:
            db = self._get_db()
            cursor = db.cursor(dictionary=True)
        except Exception as e:
            print(f"[db] connection error in rate_book: {e}")
            return False, "Koneksi database gagal."

        try:
            query_cek_pembelian = """
                SELECT COUNT(*) AS total 
                FROM orders o
                JOIN order_items oi ON o.order_id = oi.order_id
                WHERE o.user_id = %s AND oi.id_buku = %s AND o.status = 'completed'
            """
            cursor.execute(query_cek_pembelian, (user_id, id_buku))
            sudah_beli = cursor.fetchone()['total']

            if sudah_beli == 0:
                return False, "Anda hanya dapat memberikan rating pada buku yang telah dibeli."

            cursor.execute(
                "SELECT rating_id FROM ratings WHERE user_id = %s AND id_buku = %s",
                (user_id, id_buku),
            )
            existing = cursor.fetchone()

            if existing:
                cursor.execute(
                    "UPDATE ratings SET score = %s, created_at = CURRENT_TIMESTAMP WHERE rating_id = %s",
                    (score, existing['rating_id']),
                )
            else:
                cursor.execute(
                    "INSERT INTO ratings (user_id, id_buku, score) VALUES (%s, %s, %s)",
                    (user_id, id_buku, score),
                )

            db.commit()
            return True, "Rating berhasil disimpan."
        except Exception as e:
            db.rollback()
            print(f"Rate Book Error: {e}")
            return False, "Gagal memberi rating."
        finally:
            cursor.close()
            db.close()

    def get_books_catalog(self, user_id, search, category_id):
        try:
            db = self._get_db()
            cursor = db.cursor(dictionary=True)
        except Exception as e:
            print(f"[db] connection error in get_books_catalog: {e}")
            # Disesuaikan jadi 5 data agar seragam
            return False, None, None, 0, "Koneksi database gagal."

        try:
            cart_count = 0
            if self._table_exists(cursor, 'cart'):
                cursor.execute(
                    "SELECT COALESCE(SUM(quantity), 0) AS total_items FROM cart WHERE user_id = %s",
                    (user_id,),
                )
                cart_count = cursor.fetchone()['total_items'] or 0

            query = """
                    SELECT b.*, k.nama_kategori, COALESCE(AVG(r.score), 0) AS avg_rating
                    FROM buku b
                    LEFT JOIN kategori k ON b.id_kategori = k.id_kategori
                    LEFT JOIN ratings r ON b.id_buku = r.id_buku
                """
            filters = []
            values = []

            if category_id:
                filters.append("b.id_kategori = %s")
                values.append(category_id)

            if search:
                filters.append("(b.judul_buku LIKE %s OR b.penulis LIKE %s OR b.penerbit LIKE %s)")
                values.extend([f"%{search}%"] * 3)

            if filters:
                query += " WHERE " + " AND ".join(filters)

            query += " GROUP BY b.id_buku ORDER BY b.id_buku DESC"
            cursor.execute(query, tuple(values))
            books = cursor.fetchall()

            cursor.execute(
                """
                SELECT k.id_kategori, k.nama_kategori, COUNT(b.id_buku) AS count
                FROM kategori k
                LEFT JOIN buku b ON b.id_kategori = k.id_kategori
                GROUP BY k.id_kategori
                ORDER BY k.nama_kategori ASC
                """
            )
            categories = cursor.fetchall()
            
            # FIX: Ditambahkan None di akhir agar totalnya pas 5 data
            return True, books, categories, cart_count, None
            
        except Exception as e:
            print(f"Error fetching books: {e}")
            # Pas 5 data
            return False, [], [], 0, "Gagal mengambil data buku."
        finally:
            cursor.close()
            db.close()