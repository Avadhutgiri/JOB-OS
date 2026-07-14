from collections.abc import Sequence
from typing import Generic, TypeVar
from uuid import UUID

from sqlalchemy import Select, select
from sqlalchemy.ext.asyncio import AsyncSession

from backend.core.exceptions import NotFoundError

ModelT = TypeVar("ModelT")


class Repository(Generic[ModelT]):
    def __init__(self, session: AsyncSession) -> None:
        self.session = session

    async def _execute(self, statement: Select[tuple[ModelT]]) -> Sequence[ModelT]:
        result = await self.session.execute(statement)
        return result.scalars().all()

    async def get_by_id(self, model: type[ModelT], entity_id: UUID) -> ModelT:
        result = await self.session.get(model, entity_id)
        if result is None:
            raise NotFoundError(f"{model.__name__} {entity_id} was not found")
        return result
