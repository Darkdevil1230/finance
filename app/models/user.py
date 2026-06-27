from sqlalchemy import Column, Integer, String, Enum
from app.db.database import Base
import enum
from sqlalchemy.orm import relationship


class UserRole(str, enum.Enum):
    viewer = "viewer"
    analyst = "analyst"
    admin = "admin"


class UserStatus(str, enum.Enum):
    active = "active"
    inactive = "inactive"


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100))
    email = Column(String(100), unique=True, index=True)
    password = Column(String(255))
    role = Column(Enum(UserRole), default=UserRole.viewer)
    status = Column(Enum(UserStatus), default=UserStatus.active)
    records = relationship("FinancialRecord", back_populates="user")