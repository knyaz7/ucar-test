from uuid import UUID

from pydantic import BaseModel

from ucar_test.domain.incidents.enums import IncidentSource, IncidentStatus


class IncidentIn(BaseModel):
    description: str
    status: IncidentStatus
    source: IncidentSource


class IncidentUpdate(IncidentIn):
    pass


class IncidentOut(IncidentIn):
    id: UUID
