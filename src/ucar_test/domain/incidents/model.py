from dataclasses import dataclass
from uuid import UUID

from .enums import IncidentSource, IncidentStatus


@dataclass(frozen=True)
class Incident:
    id: UUID
    description: str
    status: IncidentStatus
    source: IncidentSource
