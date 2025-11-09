from pydantic import BaseModel

from ucar_test.domain.incidents.enums import IncidentStatus


class IncidentFilter(BaseModel):
    status: IncidentStatus | None = None
