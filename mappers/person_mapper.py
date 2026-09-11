from models.person import Person
from schemas.person_schema import PersonRequest, PersonResponse, PersonUpdateRequest
from mappers.email_mapper import EmailDetailsMapper
from mappers.address_mapper import AddressMapper


class PersonMapper:

    def __init__(self):
        self.email_mapper = EmailDetailsMapper()
        self.address_mapper = AddressMapper()

    def to_entity(self, request: PersonRequest) -> Person:
        person = Person(
            first_name=request.firstName,
            last_name=request.lastName,
            role=request.role
        )
        person.email_details = self.email_mapper.to_entity(request.emailDetails)
        person.address = self.address_mapper.to_entity(request.address)
        return person

    def update_entity(self, person: Person, request: PersonUpdateRequest) -> Person:
        person.first_name = request.firstName
        person.last_name = request.lastName
        person.role = request.role

        self.email_mapper.update_entity(
            person.email_details,
            request.emailDetails
        )
        self.address_mapper.update_entity(
            person.address,
            request.address
        )
        return person

    def to_response(self, person: Person) -> PersonResponse:
        return PersonResponse(
            id=person.id,
            firstName=person.first_name,
            lastName=person.last_name,
            role=person.role,
            emailDetails=self.email_mapper.to_response(person.email_details),
            address=self.address_mapper.to_response(person.address)
        )
