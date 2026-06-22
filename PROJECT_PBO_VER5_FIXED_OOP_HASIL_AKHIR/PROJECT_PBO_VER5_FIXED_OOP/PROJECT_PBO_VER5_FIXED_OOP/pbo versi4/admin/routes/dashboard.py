"""
admin/routes/dashboard.py

Dashboard Admin — menggunakan decorator dari admin/decorators.py
(bukan mendefinisikan ulang admin_required secara lokal).
"""

from flask import Blueprint, render_template, session, redirect, url_for, flash
from models.database import get_db_connection
from admin.decorators import admin_required

admin_dashboard_bp = Blueprint(
    'admin_dashboard', __name__,
    url_prefix='/admin',
    template_folder='../templates',
)


@admin_dashboard_bp.route('/dashboard')
@admin_required
def dashboard():
    """Dashboard utama admin."""
    db = get_db_connection()
    cursor = db.cursor(dictionary=True)
    try:
        cursor.execute("""
            SELECT
                COUNT(DISTINCT user_id) as total_customers,
                COUNT(*) as total_orders,
                COALESCE(SUM(total_amount), 0) as total_revenue,
                COALESCE(SUM(total_amount), 0) as total_income
            FROM orders
            WHERE TRIM(LOWER(status)) != 'cancelled'
        """)
        stats = cursor.fetchone()

        try:
            cursor.execute("""
                SELECT o.*, u.name, u.email
                FROM orders o
                JOIN users u ON o.user_id = u.user_id
                ORDER BY o.created_at DESC LIMIT 5
            """)
            recent_orders = cursor.fetchall()
        except Exception:
            recent_orders = []

        cursor.execute("SELECT COUNT(*) as total_books FROM buku")
        books_stat = cursor.fetchone()

        try:
            cursor.execute("""
                SELECT COUNT(*) as pending_orders
                FROM orders WHERE status IN ('Pending', 'pending')
            """)
            notification_count = cursor.fetchone()['pending_orders'] or 0
        except Exception:
            notification_count = 0

        return render_template('admin_dashboard.html',
                               stats=stats,
                               recent_orders=recent_orders,
                               books_stat=books_stat,
                               notification_count=notification_count)

    except Exception as e:
        print(f"Dashboard Error: {e}")
        flash('Terjadi kesalahan saat memuat dashboard.', 'error')
        return render_template('admin_dashboard.html',
                               stats={'total_customers': 0, 'total_orders': 0, 'total_revenue': 0},
                               recent_orders=[],
                               books_stat={'total_books': 0},
                               notification_count=0)
    finally:
        cursor.close()
        db.close()


@admin_dashboard_bp.route('/revenue-details')
@admin_required
def revenue_details():
    """Detail pendapatan per buku untuk admin."""
    db = get_db_connection()
    cursor = db.cursor(dictionary=True)
    try:
        cursor.execute("""
            SELECT
                oi.id_buku,
                COALESCE(oi.judul_buku_snapshot, b.judul_buku, 'Buku telah dihapus') AS judul_buku,
                COALESCE(oi.penulis_snapshot, b.penulis, '-') AS penulis,
                oi.unit_price,
                SUM(oi.quantity) AS total_quantity,
                SUM(oi.subtotal) AS total_revenue
            FROM order_items oi
            JOIN orders o ON oi.order_id = o.order_id
            LEFT JOIN buku b ON oi.id_buku = b.id_buku
            WHERE TRIM(LOWER(o.status)) != 'cancelled'
            GROUP BY oi.id_buku, judul_buku, penulis, oi.unit_price
            ORDER BY total_revenue DESC
        """)
        revenue_rows = cursor.fetchall()
        return render_template('admin_revenue_details.html', revenue_rows=revenue_rows)
    except Exception as e:
        print(f"Revenue Details Error: {e}")
        flash('Gagal memuat rincian pendapatan.', 'error')
        return render_template('admin_revenue_details.html', revenue_rows=[])
    finally:
        cursor.close()
        db.close()


@admin_dashboard_bp.route('/report')
@admin_required
def report():
    """Laporan penjualan harian (rekap per tanggal & status)."""
    db = get_db_connection()
    cursor = db.cursor(dictionary=True)
    try:
        cursor.execute("""
            SELECT DATE(created_at) AS order_date,
                   status,
                   COUNT(*) AS order_count,
                   COALESCE(SUM(total_amount), 0) AS total_amount
            FROM orders
            GROUP BY order_date, status
            ORDER BY order_date DESC
        """)
        report_rows = cursor.fetchall()
        return render_template('admin_report.html', report=report_rows)
    except Exception as e:
        print(f"Admin Report Error: {e}")
        flash('Gagal memuat laporan penjualan.', 'error')
        return render_template('admin_report.html', report=[])
    finally:
        cursor.close()
        db.close()
