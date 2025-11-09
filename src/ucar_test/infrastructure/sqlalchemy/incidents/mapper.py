from ucar_test.domain.incidents.model import Incident

from .table import IncidentOrm


def to_domain(entity: IncidentOrm) -> Incident:
    return Incident(
        id=entity.id,
        description=entity.description,
        status=entity.status,
        source=entity.source,
    )
