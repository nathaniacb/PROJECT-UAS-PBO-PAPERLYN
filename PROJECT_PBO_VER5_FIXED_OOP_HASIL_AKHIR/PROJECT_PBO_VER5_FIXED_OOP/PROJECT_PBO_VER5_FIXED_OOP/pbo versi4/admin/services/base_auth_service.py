from abc import ABC, abstractmethod
from werkzeug.security import check_password_hash, generate_password_hash


class BaseAuthService(ABC):
    @abstractmethod
    def authenticate_user(self, identifier: str, password: str):
        raise NotImplementedError

    @abstractmethod
    def create_session(self, user_data: dict) -> dict:
        raise NotImplementedError

    @abstractmethod
    def destroy_session(self) -> None:
        raise NotImplementedError

    @abstractmethod
    def verify_session(self, session_data: dict) -> bool:
        raise NotImplementedError

    def _hash_password(self, plain_password: str) -> str:
        return generate_password_hash(plain_password)

    def _verify_password(self, plain_password: str, hashed_password: str) -> bool:
        return check_password_hash(hashed_password, plain_password)

    def __validate_credentials(self, identifier: str, password: str) -> bool:
        if not identifier or not password:
            return False
        if len(identifier.strip()) < 3:
            return False
        if len(password) < 1:
            return False
        return True

    def _is_credentials_valid(self, identifier: str, password: str) -> bool:
        return self.__validate_credentials(identifier, password)

    def _get_initials(self, full_name: str) -> str:
        if not full_name:
            return "A"
        parts = full_name.strip().split()
        if len(parts) == 1:
            return parts[0][0].upper()
        return (parts[0][0] + parts[-1][0]).upper()
