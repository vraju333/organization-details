from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship

from database import Base


class Person(Base):
    __tablename__ = "persons"

    id = Column(Integer, primary_key=True, index=True)
    organization_id = Column(Integer, ForeignKey("organizations.id"), nullable=False)

    first_name = Column(String, nullable=False)
    last_name = Column(String, nullable=False)
    role = Column(String, nullable=True)

    organization = relationship("Organization", back_populates="persons")
    email_details = relationship(
        "EmailDetails",
        back_populates="person",
        uselist=False,
        cascade="all, delete-orphan"
    )
    address = relationship(
        "Address",
        back_populates="person",
        uselist=False,
        cascade="all, delete-orphan"
    )
