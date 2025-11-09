from typing import Annotated
from uuid import UUID

from dependency_injector.wiring import Provide, inject
from fastapi import APIRouter, Depends, status
from fastapi_cache.decorator import cache

from ucar_test.application.incidents.dto import IncidentIn, IncidentOut, IncidentUpdate
from ucar_test.application.incidents.filter import IncidentFilter
from ucar_test.application.incidents.service import IncidentService
from ucar_test.application.interfaces.common.pagination import Paginated, Pagination
from ucar_test.infrastructure.di.container import Container
from ucar_test.infrastructure.fastapi.dependencies.incidents import get_incident_filter
from ucar_test.infrastructure.fastapi.dependencies.pagination import get_pagination

incidents_router = APIRouter(prefix="/incidents", tags=["Incidents"])


@incidents_router.get("/", response_model=Paginated[IncidentOut])
@cache(10)
@inject
async def get_incidents(
    pagination: Annotated[Pagination, Depends(get_pagination)],
    incident_filter: Annotated[IncidentFilter, Depends(get_incident_filter)],
    incidents_service: Annotated[
        IncidentService, Depends(Provide[Container.incidents_service])
    ],
) -> Paginated[IncidentOut]:
    return await incidents_service.get_all(pagination, incident_filter)


@incidents_router.post(
    "/", response_model=IncidentOut, status_code=status.HTTP_201_CREATED
)
@inject
async def create_incident(
    payload: IncidentIn,
    incidents_service: Annotated[
        IncidentService, Depends(Provide[Container.incidents_service])
    ],
) -> IncidentOut:
    return await incidents_service.create(payload)


@incidents_router.put("/{incident_id}", response_model=IncidentOut)
@inject
async def update_incident(
    incident_id: UUID,
    payload: IncidentUpdate,
    incidents_service: Annotated[
        IncidentService, Depends(Provide[Container.incidents_service])
    ],
) -> IncidentOut:
    return await incidents_service.update_by_id(incident_id, payload)
