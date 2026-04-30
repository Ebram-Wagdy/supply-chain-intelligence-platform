from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, update, delete
from typing import TypeVar, Generic, Type
from app.database import Base

ModelType = TypeVar("ModelType", bound=Base)


class BaseTenantRepository(Generic[ModelType]):
    """
    Every method here automatically filters by org_id.
    Sub-classes never need to remember to add the org filter —
    it's structurally impossible to forget.
    """

    def __init__(self, model: Type[ModelType], db: AsyncSession, org_id: str):
        self.model = model
        self.db = db
        self.org_id = org_id  # Injected from the JWT token

    async def get_all(self) -> list[ModelType]:
        result = await self.db.execute(
            select(self.model).where(self.model.org_id == self.org_id)
        )
        return result.scalars().all()

    async def get_by_id(self, record_id: str) -> ModelType | None:
        result = await self.db.execute(
            select(self.model).where(
                self.model.id == record_id,
                self.model.org_id == self.org_id   # ← always double-checked
            )
        )
        return result.scalar_one_or_none()

    async def create(self, obj: ModelType) -> ModelType:
        obj.org_id = self.org_id   # Force-set org_id before insert
        self.db.add(obj)
        await self.db.flush()      # Get the ID without committing yet
        return obj

    async def delete(self, record_id: str) -> bool:
        result = await self.db.execute(
            delete(self.model).where(
                self.model.id == record_id,
                self.model.org_id == self.org_id
            )
        )
        return result.rowcount > 0