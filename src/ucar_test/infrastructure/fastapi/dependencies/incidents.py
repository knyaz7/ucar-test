from fastapi import Query

from ucar_test.application.incidents.filter import IncidentFilter
from ucar_test.domain.incidents.enums import IncidentStatus


def get_incident_filter(status: IncidentStatus | None = Query(None)) -> IncidentFilter:  # noqa: B008
    return IncidentFilter(status=status)
