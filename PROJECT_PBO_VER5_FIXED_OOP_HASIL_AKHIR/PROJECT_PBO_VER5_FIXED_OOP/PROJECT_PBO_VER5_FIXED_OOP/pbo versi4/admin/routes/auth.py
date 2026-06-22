"""
admin/routes/auth.py

Re-export admin_auth_bp dari admin/auth.py agar struktur import di main.py
tidak perlu diubah.

Semua logika auth sudah dipindahkan ke:
  - admin/auth.py                    (routes + thin controller)
  - services/admin_auth_service.py   (business logic OOP)
  - admin/decorators.py              (decorators)
"""

from admin.auth import admin_auth_bp  # noqa: F401 — re-export

__all__ = ['admin_auth_bp']
