from uuid import UUID

from sqlalchemy import ColumnElement

from ucar_test.application.incidents.dto import IncidentIn, IncidentUpdate
from ucar_test.application.incidents.filter import IncidentFilter
from ucar_test.application.incidents.repo import IncidentRepotisory
from ucar_test.application.interfaces.common.pagination import Paginated, Pagination
from ucar_test.domain.incidents.model import Incident
from ucar_test.infrastructure.sqlalchemy.incidents.mapper import to_domain
from ucar_test.infrastructure.sqlalchemy.setup.base_repo import AlchemyRepo

from .table import IncidentOrm


class AlchemyIncidentRepo(IncidentRepotisory, AlchemyRepo[IncidentOrm]):
    model = IncidentOrm

    async def get_all(
        self, pagination: Pagination, filter: IncidentFilter | None = None
    ) -> Paginated[Incident]:
        conditions: list[ColumnElement[bool]] = []

        if filter and filter.status:
            conditions.append(IncidentOrm.status == filter.status)

        rows, count = await self._get_paginated(pagination, *conditions)
        return Paginated(count=count, data=[to_domain(row) for row in rows])

    async def create(self, payload: IncidentIn) -> Incident:
        entity = await self._create(payload.model_dump())
        return to_domain(entity)

    async def update_by_id(
        self, incident_id: UUID, payload: IncidentUpdate
    ) -> Incident:
        entity = await self._update_by_id(incident_id, payload.model_dump())
        return to_domain(entity)
