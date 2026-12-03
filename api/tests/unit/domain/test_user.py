import pytest

from datetime import UTC, datetime
from uuid import UUID, uuid4

from domain.entities.user import User


class TestUser:
    def test_create_normalizes_email_and_populates_defaults(self) -> None:
        user = User.create(email="  Ana@Exemplo.COM  ", password_hash="hashed_pw")

        assert isinstance(user.id, UUID)
        assert user.email == "ana@exemplo.com"
        assert user.password_hash == "hashed_pw"
        assert isinstance(user.created_at, datetime)
        assert user.created_at.tzinfo is UTC


    def test_create_generates_unique_ids(self) -> None:
            user_1 = User.create(email="a@example.com", password_hash="h1")
            user_2 = User.create(email="b@example.com", password_hash="h2")

            assert user_1.id != user_2.id
    
    
    def test_direct_instantiation_keeps_explicit_values(self) -> None:
        user_id = uuid4()
        timestamp = datetime(2026, 1, 1, 12, 0, tzinfo=UTC)

        user = User(
            id=user_id,
            email="user@example.com",
            password_hash="hash",
            created_at=timestamp,
        )

        assert user.id == user_id
        assert user.created_at == timestamp