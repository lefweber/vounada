from __future__ import annotations

from dataclasses import dataclass
from datetime import UTC, datetime
from uuid import UUID, uuid4

from domain.exceptions import InvalidAreaError
from domain.value_objects.area_color import AreaColor
from domain.value_objects.polygon import Polygon

MAX_NAME_LENGTH = 100


def _clean_name(name: str) -> str:
    name = name.strip()
    if not name:
        raise InvalidAreaError("O nome da área não pode ser vazio.")
    if len(name) > MAX_NAME_LENGTH:
        raise InvalidAreaError(f"O nome da área deve ter no máximo {MAX_NAME_LENGTH} caracteres.")
    return name


@dataclass
class Area:
    id: UUID
    user_id: UUID
    name: str
    color: AreaColor
    polygon: Polygon
    created_at: datetime
    updated_at: datetime

    @classmethod
    def create(
        cls,
        *,
        user_id: UUID,
        name: str,
        color: AreaColor,
        polygon: Polygon,
        now: datetime | None = None,
    ) -> Area:
        now = now or datetime.now(UTC)
        return cls(
            id=uuid4(),
            user_id=user_id,
            name=_clean_name(name),
            color=color,
            polygon=polygon,
            created_at=now,
            updated_at=now,
        )

    def update(
        self,
        *,
        name: str | None = None,
        color: AreaColor | None = None,
        polygon: Polygon | None = None,
        now: datetime | None = None,
    ) -> None:
        if name is not None:
            self.name = _clean_name(name)
        if color is not None:
            self.color = color
        if polygon is not None:
            self.polygon = polygon
        self.updated_at = now or datetime.now(UTC)