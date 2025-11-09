from uuid import UUID

from ucar_test.application.incidents.dto import IncidentIn, IncidentOut, IncidentUpdate
from ucar_test.application.incidents.filter import IncidentFilter
from ucar_test.application.incidents.repo import IncidentRepotisory
from ucar_test.application.interfaces.common.pagination import Paginated, Pagination
from ucar_test.application.interfaces.common.uow import UnitOfWork


class IncidentService:
    def __init__(self, incident_repo: IncidentRepotisory, uow: UnitOfWork):
        self.incident_repo = incident_repo
        self.uow = uow

    async def get_all(
        self, pagination: Pagination, filter: IncidentFilter
    ) -> Paginated[IncidentOut]:
        async with self.uow:
            incidents = await self.incident_repo.get_all(pagination, filter)
        return Paginated(
            data=[
                IncidentOut.model_validate(i, from_attributes=True)
                for i in incidents.data
            ],
            count=incidents.count,
        )

    async def create(self, payload: IncidentIn) -> IncidentOut:
        async with self.uow as uow:
            incident = await self.incident_repo.create(payload)
            await uow.commit()
        return IncidentOut.model_validate(incident, from_attributes=True)

    async def update_by_id(
        self, incident_id: UUID, payload: IncidentUpdate
    ) -> IncidentOut:
        async with self.uow as uow:
            incident = await self.incident_repo.update_by_id(incident_id, payload)
            await uow.commit()
        return IncidentOut.model_validate(incident, from_attributes=True)
