from __future__ import annotations

import math
from collections.abc import Mapping
from dataclasses import dataclass
from typing import Any

from domain.exceptions import InvalidPolygonError

# GeoJSON (longitude, latitude)
Position = tuple[float, float]


@dataclass(frozen=True, slots=True)
class Polygon:

    ring: tuple[Position, ...]

    def __post_init__(self) -> None:
        if len(self.ring) < 4:
            raise InvalidPolygonError(
                "O polígono precisa de pelo menos 3 pontos distintos mais o ponto de fechamento."
            )
        for lon, lat in self.ring:
            if not (math.isfinite(lon) and math.isfinite(lat)):
                raise InvalidPolygonError("Coordenadas devem ser números finitos.")
            if not -180 <= lon <= 180:
                raise InvalidPolygonError(f"Longitude fora do intervalo [-180, 180]: {lon}")
            if not -90 <= lat <= 90:
                raise InvalidPolygonError(f"Latitude fora do intervalo [-90, 90]: {lat}")
        if self.ring[0] != self.ring[-1]:
            raise InvalidPolygonError("O polígono não está fechado (primeiro e último ponto diferem).")
        if len(set(self.ring[:-1])) < 3:
            raise InvalidPolygonError("O polígono precisa de pelo menos 3 pontos distintos.")

    @classmethod
    def from_geojson(cls, geojson: Mapping[str, Any]) -> Polygon:
        if geojson.get("type") != "Polygon":
            raise InvalidPolygonError("A geometria deve ser do tipo 'Polygon'.")

        coordinates = geojson.get("coordinates")
        if not isinstance(coordinates, (list, tuple)) or len(coordinates) != 1:
            raise InvalidPolygonError("Informe exatamente um anel de coordenadas (buracos não são suportados).")

        raw_ring = coordinates[0]
        if not isinstance(raw_ring, (list, tuple)):
            raise InvalidPolygonError("O anel deve ser uma lista de posições.")

        ring: list[Position] = []
        for position in raw_ring:
            if (
                not isinstance(position, (list, tuple))
                or len(position) != 2
                or any(isinstance(v, bool) or not isinstance(v, (int, float)) for v in position)
            ):
                raise InvalidPolygonError("Cada posição deve ser [longitude, latitude].")
            ring.append((float(position[0]), float(position[1])))

        return cls(ring=tuple(ring))

    def to_geojson(self) -> dict[str, Any]:
        return {
            "type": "Polygon",
            "coordinates": [[[lon, lat] for lon, lat in self.ring]],
        }