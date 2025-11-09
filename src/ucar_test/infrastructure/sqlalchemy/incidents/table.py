from sqlalchemy.orm import Mapped

from ucar_test.infrastructure.sqlalchemy.setup.base_model import Base


class IncidentOrm(Base):
    __tablename__ = "incidents"

    description: Mapped[str]

    # We could have used native DBMS enums here, but it's hard to migrate them in future
    status: Mapped[str]
    source: Mapped[str]
