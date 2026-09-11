from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship

from database import Base


class EmailDetails(Base):
    __tablename__ = "email_details"

    id = Column(Integer, primary_key=True, index=True)
    person_id = Column(Integer, ForeignKey("persons.id"), unique=True, nullable=False)

    primary_email = Column(String, nullable=False)
    secondary_email = Column(String, nullable=True)

    person = relationship("Person", back_populates="email_details")
