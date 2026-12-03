from abc import ABC, abstractmethod
from uuid import UUID

from domain.entities.area import Area


class AreaRepository(ABC):
    """Todas as consultas recebem o dono: um usuário nunca alcança áreas de outro."""

    @abstractmethod
    def add(self, area: Area) -> None: ...

    @abstractmethod
    def get(self, area_id: UUID, owner_id: UUID) -> Area | None: ...

    @abstractmethod
    def list_by_owner(self, owner_id: UUID) -> list[Area]: ...

    @abstractmethod
    def update(self, area: Area) -> None: ...

    @abstractmethod
    def delete(self, area_id: UUID, owner_id: UUID) -> bool:
        """Retorna True se apagou, False se não existia (ou não era do usuário)."""