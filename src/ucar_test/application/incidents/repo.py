from abc import ABC, abstractmethod
from uuid import UUID

from ucar_test.application.incidents.dto import IncidentIn, IncidentUpdate
from ucar_test.application.incidents.filter import IncidentFilter
from ucar_test.application.interfaces.common.pagination import Paginated, Pagination
from ucar_test.domain.incidents.model import Incident


class IncidentRepotisory(ABC):
    @abstractmethod
    async def get_all(
        self, pagination: Pagination, filter: IncidentFilter | None = None
    ) -> Paginated[Incident]: ...

    @abstractmethod
    async def create(self, payload: IncidentIn) -> Incident: ...

    @abstractmethod
    async def update_by_id(
        self, incident_id: UUID, payload: IncidentUpdate
    ) -> Incident: ...
