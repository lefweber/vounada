import pytest

from domain.exceptions import InvalidPolygonError
from domain.value_objects.polygon import Polygon

VALID = {
    "type": "Polygon",
    "coordinates": [[[-46.65, -23.56], [-46.64, -23.56], [-46.64, -23.55], [-46.65, -23.56]]],
}


def test_from_geojson_roundtrip() -> None:
    polygon = Polygon.from_geojson(VALID)

    assert polygon.to_geojson() == VALID


def test_rejects_wrong_geometry_type() -> None:
    with pytest.raises(InvalidPolygonError):
        Polygon.from_geojson({"type": "Point", "coordinates": [-46.65, -23.56]})


def test_rejects_open_ring() -> None:
    open_ring = {"type": "Polygon", "coordinates": [[[0, 0], [1, 0], [1, 1], [0, 1]]]}

    with pytest.raises(InvalidPolygonError, match="fechado"):
        Polygon.from_geojson(open_ring)


def test_rejects_too_few_points() -> None:
    line = {"type": "Polygon", "coordinates": [[[0, 0], [1, 1], [0, 0]]]}

    with pytest.raises(InvalidPolygonError):
        Polygon.from_geojson(line)


def test_rejects_repeated_points_that_are_not_a_real_area() -> None:
    degenerate = {"type": "Polygon", "coordinates": [[[0, 0], [1, 1], [1, 1], [0, 0]]]}

    with pytest.raises(InvalidPolygonError, match="distintos"):
        Polygon.from_geojson(degenerate)


def test_rejects_latitude_out_of_range() -> None:
    bad = {"type": "Polygon", "coordinates": [[[0, 0], [1, 0], [1, 95], [0, 0]]]}

    with pytest.raises(InvalidPolygonError, match="Latitude"):
        Polygon.from_geojson(bad)


def test_rejects_holes() -> None:
    ring = [[0, 0], [4, 0], [4, 4], [0, 0]]
    with_hole = {"type": "Polygon", "coordinates": [ring, ring]}

    with pytest.raises(InvalidPolygonError, match="buracos"):
        Polygon.from_geojson(with_hole)


def test_rejects_malformed_position() -> None:
    bad = {"type": "Polygon", "coordinates": [[[0, 0], [1], [1, 1], [0, 0]]]}

    with pytest.raises(InvalidPolygonError):
        Polygon.from_geojson(bad)