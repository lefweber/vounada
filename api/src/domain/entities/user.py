from __future__ import annotations

from dataclasses import dataclass, field
from datetime import UTC, datetime
from uuid import UUID, uuid4


@dataclass
class User:
    id: UUID
    email: str
    password_hash: str
    created_at: datetime = field(default_factory=lambda: datetime.now(UTC))

    @classmethod
    def create(cls, *, email: str, password_hash: str) -> User:
        # Normaliza para que "Ana@x.com" e "ana@x.com" sejam o mesmo usuário
        return cls(id=uuid4(), email=email.strip().lower(), password_hash=password_hash)