from models.email_details import EmailDetails
from schemas.email_schema import EmailDetailsRequest, EmailDetailsResponse


class EmailDetailsMapper:

    def to_entity(self, request: EmailDetailsRequest) -> EmailDetails:
        return EmailDetails(
            primary_email=request.primaryEmail,
            secondary_email=request.secondaryEmail
        )

    def update_entity(
        self,
        entity: EmailDetails,
        request: EmailDetailsRequest
    ) -> EmailDetails:
        entity.primary_email = request.primaryEmail
        entity.secondary_email = request.secondaryEmail
        return entity

    def to_response(self, entity: EmailDetails | None) -> EmailDetailsResponse | None:
        if entity is None:
            return None

        return EmailDetailsResponse(
            primaryEmail=entity.primary_email,
            secondaryEmail=entity.secondary_email
        )
