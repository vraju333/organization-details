from sqlalchemy.orm import Session, joinedload

from models.person import Person
from models.email_details import EmailDetails
from sqlalchemy import func


class PersonRepository:

    def primary_email_exists(self, db: Session, primary_email: str, exclude_id: int | None = None) -> bool:
        query = db.query(EmailDetails).filter(func.lower(func.trim(EmailDetails.primary_email)) == primary_email.strip().lower())
        if exclude_id is not None:
            query = query.filter(EmailDetails.person_id != exclude_id)
        return query.first() is not None

    def save(self, db: Session, person: Person) -> Person:
        db.add(person)
        db.commit()
        db.refresh(person)
        return self.find_by_id(db, person.id)

    def find_by_id(self, db: Session, person_id: int) -> Person | None:
        return (
            db.query(Person)
            .options(
                joinedload(Person.email_details),
                joinedload(Person.address)
            )
            .filter(Person.id == person_id)
            .first()
        )

    def delete(self, db: Session, person: Person) -> None:
        db.delete(person)
        db.commit()
