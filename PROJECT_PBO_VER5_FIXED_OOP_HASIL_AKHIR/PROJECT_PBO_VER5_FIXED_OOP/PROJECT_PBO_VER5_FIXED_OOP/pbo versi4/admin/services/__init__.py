"""Admin-local services package.

This package contains business logic services that belong to the admin
subsystem. Keeping services under `admin.services` enforces the
developer request to colocate admin services with admin code.
"""

from .admin_auth_service import AdminAuthService

__all__ = ['AdminAuthService']
