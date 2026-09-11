from sqlalchemy.orm import Session, joinedload

from models.organization import Organization
from models.person import Person


class OrganizationRepository:

    def save(self, db: Session, organization: Organization) -> Organization:
        db.add(organization)
        db.commit()
        db.refresh(organization)
        return self.find_by_id(db, organization.id)

    def find_by_id(self, db: Session, organization_id: int) -> Organization | None:
        return (
            db.query(Organization)
            .options(
                joinedload(Organization.persons).joinedload(Person.email_details),
                joinedload(Organization.persons).joinedload(Person.address)
            )
            .filter(Organization.id == organization_id)
            .first()
        )

    def find_by_code(self, db: Session, organization_code: str) -> Organization | None:
        return (
            db.query(Organization)
            .filter(Organization.organization_code == organization_code)
            .first()
        )

    def delete(self, db: Session, organization: Organization) -> None:
        db.delete(organization)
        db.commit()
