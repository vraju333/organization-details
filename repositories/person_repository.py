from sqlalchemy.orm import Session, joinedload

from models.person import Person


class PersonRepository:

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
