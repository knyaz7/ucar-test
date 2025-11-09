from dependency_injector import containers, providers
from redis.asyncio import Redis  # type: ignore[reportMissingTypeStubs]

from ucar_test.application.incidents.service import IncidentService
from ucar_test.infrastructure.sqlalchemy.incidents.repo import AlchemyIncidentRepo
from ucar_test.infrastructure.sqlalchemy.setup.engine import async_session_factory
from ucar_test.infrastructure.sqlalchemy.uow import AlchemyUnitOfWork
from ucar_test.utils.config.settings import get_settings

settings = get_settings()


class Container(containers.DeclarativeContainer):
    wiring_config = containers.WiringConfiguration(
        packages=["ucar_test.infrastructure.fastapi.endpoints.v1"]
    )  # fastapi integration

    redis = providers.Singleton(
        Redis.from_url,  # type: ignore[reportUnknownMemberType]
        settings.redis_dsn,
    )

    al_session = providers.ContextLocalSingleton(async_session_factory)

    alchemy_uow = providers.Factory(AlchemyUnitOfWork, session=al_session)

    incidents_repo = providers.Factory(AlchemyIncidentRepo, session=al_session)

    incidents_service = providers.Factory(
        IncidentService, incident_repo=incidents_repo, uow=alchemy_uow
    )
