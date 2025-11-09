from collections.abc import Mapping, Sequence
from typing import Any, overload
from uuid import UUID

from sqlalchemy import ColumnElement, delete, func, insert, select, update
from sqlalchemy.ext.asyncio import AsyncSession

from ucar_test.application.exceptions.app_error import NotFound
from ucar_test.application.interfaces.common.pagination import Pagination
from ucar_test.utils.logging.logger import get_logger

from .base_model import Base

logger = get_logger(__name__)


class AlchemyRepo[T: Base]:
    model: type[T]

    def __init__(self, session: AsyncSession):
        self._session = session

    async def _get_all(self, *conditions: ColumnElement[bool]) -> Sequence[T]:
        query = self._build_query(*conditions)
        res = await self._session.execute(query)
        return res.scalars().all()

    async def _get_paginated(
        self, pagination: Pagination, *conditions: ColumnElement[bool]
    ) -> tuple[Sequence[T], int]:
        query = self._build_query(*conditions)

        count_query = select(func.count()).select_from(query.subquery())
        total = (await self._session.execute(count_query)).scalar_one()

        query = query.limit(pagination.limit).offset(pagination.offset)
        res = await self._session.execute(query)
        return res.scalars().all(), total

    async def _get_by_id(self, id: UUID) -> T | None:
        query = select(self.model).where(self.model.id == id)
        res = await self._session.execute(query)
        return res.scalar_one_or_none()

    async def _count(self) -> int:
        query = select(func.count(self.model.id))
        res = await self._session.execute(query)
        return res.scalar_one()

    @overload
    async def _create(self, values: Mapping[str, Any]) -> T: ...
    @overload
    async def _create(self, values: Sequence[Mapping[str, Any]]) -> Sequence[T]: ...

    async def _create(
        self, values: Mapping[str, Any] | Sequence[Mapping[str, Any]]
    ) -> T | Sequence[T]:
        stmt = insert(self.model).values(values).returning(self.model)
        res = await self._session.execute(stmt)
        if isinstance(values, dict):
            created_entity = res.scalar_one()
            logger.debug(f"Created {created_entity}")
            return created_entity
        created_entities = res.scalars().all()
        logger.debug(
            "Created %s entities of %s",
            len(created_entities),
            self.model.__class__.__name__,
        )
        return created_entities

    @overload
    async def _add_relation[V: type[Base]](
        self, link_model: V, values: Mapping[str, Any]
    ) -> V: ...
    @overload
    async def _add_relation[V: type[Base]](
        self, link_model: V, values: Sequence[Mapping[str, Any]]
    ) -> Sequence[V]: ...

    async def _add_relation[V: type[Base]](
        self, link_model: V, values: Mapping[str, Any] | Sequence[Mapping[str, Any]]
    ) -> V | Sequence[V]:
        stmt = insert(link_model).values(values).returning(link_model)
        res = await self._session.execute(stmt)
        if isinstance(values, dict):
            created = res.scalar_one()
            logger.debug(f"Created {created}")
            return created
        created_entities = res.scalars().all()
        logger.debug(
            "Created %s entities of %s",
            len(created_entities),
            link_model.__class__.__name__,
        )
        return created_entities

    async def _drop_relation(self, link_model: type[Base], *conditions: Any) -> int:
        stmt = delete(link_model)
        if conditions:
            stmt = stmt.where(*conditions)
        res = await self._session.execute(stmt)
        deleted: int = getattr(res, "rowcount", 0)
        logger.debug("Deleted %s relations from %s", deleted, link_model.__name__)
        return deleted

    async def _update_by_id(self, id: UUID, values: Mapping[str, Any]) -> T:
        stmt = (
            update(self.model)
            .where(self.model.id == id)
            .values(values)
            .returning(self.model)
        )
        res = await self._session.execute(stmt)
        updated = res.scalar_one_or_none()
        if updated is None:
            raise NotFound(f"{self.model.__name__[:-3]} with id={id} not found")
        logger.debug(f"Updated {updated}")
        return updated

    async def _delete(self, id: UUID) -> None:
        entity = await self._session.get(self.model, id)
        entity_repr = repr(entity)
        if not entity:
            raise NotFound(f"{self.model.__name__[:-3]} with id={id} not found")
        await self._session.delete(entity)
        logger.debug(f"Deleted {entity_repr}")

    def _build_query(self, *conditions: ColumnElement[bool]):
        query = select(self.model)
        if conditions:
            query = query.where(*conditions)
        return query
