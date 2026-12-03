from datetime import UTC, datetime
from uuid import uuid4

import pytest

from domain.entities.area import Area
from domain.exceptions import InvalidAreaError
from domain.value_objects.area_color import AreaColor
from domain.value_objects.polygon import Polygon

POLYGON = Polygon(ring=((0.0, 0.0), (1.0, 0.0), (1.0, 1.0), (0.0, 0.0)))


def make_area(name: str = "Av. Paulista") -> Area:
    return Area.create(user_id=uuid4(), name=name, color=AreaColor.GREEN, polygon=POLYGON)


def test_create_trims_name_and_sets_timestamps() -> None:
    area = make_area("  Av. Paulista  ")

    assert area.name == "Av. Paulista"
    assert area.created_at == area.updated_at


def test_create_rejects_blank_name() -> None:
    with pytest.raises(InvalidAreaError):
        make_area("   ")


def test_create_rejects_too_long_name() -> None:
    with pytest.raises(InvalidAreaError):
        make_area("x" * 101)


def test_update_changes_only_given_fields_and_touches_updated_at() -> None:
    area = make_area()
    later = datetime(2030, 1, 1, tzinfo=UTC)

    area.update(color=AreaColor.RED, now=later)

    assert area.color == AreaColor.RED
    assert area.name == "Av. Paulista"
    assert area.updated_at == later
    assert area.created_at != later