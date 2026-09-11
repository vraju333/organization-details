from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship

from database import Base


class Organization(Base):
    __tablename__ = "organizations"

    id = Column(Integer, primary_key=True, index=True)
    organization_code = Column(String, unique=True, nullable=False, index=True)
    organization_name = Column(String, nullable=False)
    industry = Column(String, nullable=True)

    persons = relationship(
        "Person",
        back_populates="organization",
        cascade="all, delete-orphan"
    )
