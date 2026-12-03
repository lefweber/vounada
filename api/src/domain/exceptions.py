class DomainError(Exception):
    """Base de todos os erros de regra de negócio."""


class InvalidPolygonError(DomainError):
    """O polígono não respeita as regras (GeoJSON inválido, aberto, etc.)."""


