from models.address import Address
from schemas.address_schema import AddressRequest, AddressResponse


class AddressMapper:

    def to_entity(self, request: AddressRequest) -> Address:
        return Address(
            line1=request.line1,
            line2=request.line2,
            city=request.city,
            state=request.state,
            postal_code=request.postalCode
        )

    def update_entity(self, entity: Address, request: AddressRequest) -> Address:
        entity.line1 = request.line1
        entity.line2 = request.line2
        entity.city = request.city
        entity.state = request.state
        entity.postal_code = request.postalCode
        return entity

    def to_response(self, entity: Address | None) -> AddressResponse | None:
        if entity is None:
            return None

        return AddressResponse(
            line1=entity.line1,
            line2=entity.line2,
            city=entity.city,
            state=entity.state,
            postalCode=entity.postal_code
        )
