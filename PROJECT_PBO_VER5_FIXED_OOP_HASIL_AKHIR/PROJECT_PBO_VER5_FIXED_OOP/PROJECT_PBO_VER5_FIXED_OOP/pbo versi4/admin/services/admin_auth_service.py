from .base_auth_service import BaseAuthService
from models.database import get_db_connection


class AdminAuthService(BaseAuthService):
    def __init__(self):
        self._role = 'admin'
        self._session_keys = ['admin_id', 'admin_name', 'admin_email', 'role']
        self.__db_table = 'admin'

    def authenticate_user(self, identifier: str, password: str):
        if not self._is_credentials_valid(identifier, password):
            return None

        db = get_db_connection()
        if not db:
            return None

        cursor = db.cursor(dictionary=True)
        try:
            query = f"SELECT * FROM {self.__db_table} WHERE email = %s"
            cursor.execute(query, (identifier.strip(),))
            admin = cursor.fetchone()

            if not admin:
                return None

            stored_pw = admin.get('password', '')
            # Accept legacy plaintext or hashed password
            if stored_pw == password or self._verify_password(password, stored_pw):
                return admin

            return None

        except Exception:
            return None

        finally:
            cursor.close()
            db.close()

    def create_session(self, user_data: dict) -> dict:
        # Support different column names from legacy seeds (`name` vs `admin_name`)
        admin_name = user_data.get('admin_name') or user_data.get('name') or 'Admin'
        return {
            'admin_id': user_data.get('admin_id') or user_data.get('id'),
            'admin_name': admin_name,
            'admin_email': user_data.get('email') or user_data.get('admin_email', ''),
            'role': self._role,
            'admin_initials': self._get_initials(admin_name),
        }

    def destroy_session(self) -> None:
        pass

    def verify_session(self, session_data: dict) -> bool:
        if not session_data:
            return False
        has_admin_id = bool(session_data.get('admin_id'))
        has_admin_role = session_data.get('role') == self._role
        is_session_valid = session_data.get('session_valid', False)
        return has_admin_id and has_admin_role and is_session_valid

    def get_admin_by_id(self, admin_id: int) -> dict | None:
        if not admin_id:
            return None
        db = get_db_connection()
        if not db:
            return None
        cursor = db.cursor(dictionary=True)
        try:
            query = f"SELECT admin_id, admin_name, email FROM {self.__db_table} WHERE admin_id = %s"
            cursor.execute(query, (admin_id,))
            admin = cursor.fetchone()
            if admin:
                admin['initials'] = self._get_initials(admin['admin_name'])
            return admin
        except Exception:
            return None
        finally:
            cursor.close()
            db.close()
