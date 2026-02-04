from sqlalchemy import Column, ForeignKey
from sqlalchemy.dialects.postgresql import UUID
import uuid

from database import Base

class RoleHasPermission(Base):
    __tablename__ = "role_has_permission"

    role_id = Column(UUID(as_uuid=True), ForeignKey("roles.id"), primary_key=True, default=uuid.uuid4)
    permission_id = Column(UUID(as_uuid=True), ForeignKey("permissions.id"), primary_key=True, default=uuid.uuid4)
