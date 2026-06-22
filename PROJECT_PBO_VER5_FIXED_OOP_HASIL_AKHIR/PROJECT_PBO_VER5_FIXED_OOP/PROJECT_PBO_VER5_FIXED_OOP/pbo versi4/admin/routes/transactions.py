"""
admin/routes/transactions.py

Admin Transactions Routes.
Menggunakan decorator dari admin/decorators.py (bukan local decorator).
"""

from flask import Blueprint, render_template, request, session, redirect, url_for, flash
from models.database import get_db_connection
from admin.decorators import admin_required

admin_transactions_bp = Blueprint(
    'admin_transactions', __name__,
    url_prefix='/admin/transactions',
    template_folder='../templates',
)


@admin_transactions_bp.route('/orders')
@admin_required
def view_orders():
    """Tampilkan semua pesanan/transaksi dari pembeli."""
    db = get_db_connection()
    cursor = db.cursor(dictionary=True)
    try:
        cursor.execute("SHOW TABLES LIKE 'orders'")
        if not cursor.fetchone():
            flash('Data pesanan belum tersedia di database.', 'info')
            return render_template('transactions/list.html', orders=[], summary={})

        cursor.execute("""
            SELECT o.*, u.name, u.email, u.contact, u.user_location
            FROM orders o
            JOIN users u ON o.user_id = u.user_id
            ORDER BY o.created_at DESC
        """)
        orders = cursor.fetchall()

        cursor.execute("""
            SELECT
                COUNT(CASE WHEN TRIM(LOWER(status)) != 'cancelled' THEN 1 END) as total_orders,
                COUNT(CASE WHEN TRIM(LOWER(status)) = 'pending' THEN 1 END) as pending_orders,
                COUNT(CASE WHEN TRIM(LOWER(status)) = 'completed' THEN 1 END) as completed_orders,
                COUNT(CASE WHEN TRIM(LOWER(status)) = 'cancelled' THEN 1 END) as cancelled_orders,
                COALESCE(SUM(CASE WHEN TRIM(LOWER(status)) != 'cancelled' THEN total_amount ELSE 0 END), 0) as total_revenue
            FROM orders
        """)
        summary = cursor.fetchone()

        return render_template('transactions/list.html', orders=orders, summary=summary)

    except Exception as e:
        print(f"View Orders Error: {e}")
        flash('Terjadi kesalahan saat memuat data pesanan.', 'error')
        return render_template('transactions/list.html', orders=[], summary={'total_orders': 0})
    finally:
        cursor.close()
        db.close()


@admin_transactions_bp.route('/orders/<order_id>/status', methods=['POST'])
@admin_required
def update_order_status(order_id):
    """Update status pesanan."""
    db = get_db_connection()
    cursor = db.cursor(dictionary=True)
    try:
        new_status = request.form.get('status')
        if not new_status:
            flash('Status harus dipilih!', 'error')
            return redirect(url_for('admin_transactions.view_orders'))

        cursor.execute("UPDATE orders SET status = %s WHERE order_id = %s", (new_status, order_id))
        db.commit()
        flash(f'Status pesanan berhasil diubah menjadi {new_status}', 'success')

    except Exception as e:
        print(f"Update Status Error: {e}")
        db.rollback()
        flash('Terjadi kesalahan saat mengubah status pesanan.', 'error')
    finally:
        cursor.close()
        db.close()

    return redirect(url_for('admin_transactions.view_orders'))


@admin_transactions_bp.route('/orders/<order_id>')
@admin_required
def view_order_detail(order_id):
    """Lihat detail pesanan."""
    db = get_db_connection()
    cursor = db.cursor(dictionary=True)
    try:
        cursor.execute("""
            SELECT o.*, u.name, u.email, u.contact, u.user_location
            FROM orders o
            JOIN users u ON o.user_id = u.user_id
            WHERE o.order_id = %s
        """, (order_id,))
        order = cursor.fetchone()

        if not order:
            flash('Pesanan tidak ditemukan!', 'error')
            return redirect(url_for('admin_transactions.view_orders'))

        try:
            cursor.execute("""
                SELECT oi.*,
                       COALESCE(oi.judul_buku_snapshot, b.judul_buku, 'Buku telah dihapus') AS judul_buku,
                       COALESCE(oi.penulis_snapshot, b.penulis, '-') AS penulis
                FROM order_items oi
                LEFT JOIN buku b ON oi.id_buku = b.id_buku
                WHERE oi.order_id = %s
            """, (order_id,))
            items = cursor.fetchall()
        except Exception:
            items = []

        return render_template('transactions/detail.html', order=order, items=items)

    except Exception as e:
        print(f"View Order Detail Error: {e}")
        flash('Terjadi kesalahan saat memuat detail pesanan.', 'error')
        return redirect(url_for('admin_transactions.view_orders'))
    finally:
        cursor.close()
        db.close()
