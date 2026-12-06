from models.email_details import EmailDetails
from schemas.email_schema import EmailDetailsRequest, EmailDetailsResponse
# ORG-8: Centralized configuration for blocked primary email domains.

def normalize_email(value: str | None) -> str | None:
    return None if value is None else value.strip().lower()


class EmailDetailsMapper:

    def to_entity(self, request: EmailDetailsRequest) -> EmailDetails:
        return EmailDetails(
            primary_email=normalize_email(request.primaryEmail),
            secondary_email=normalize_email(request.secondaryEmail),
            backup_email=normalize_email(request.backupEmail)
        )

    def update_entity(
        self,
        entity: EmailDetails,
        request: EmailDetailsRequest
    ) -> EmailDetails:
        entity.primary_email = normalize_email(request.primaryEmail)
        entity.secondary_email = normalize_email(request.secondaryEmail)
        entity.backup_email = normalize_email(request.backupEmail)
        return entity

    def to_response(self, entity: EmailDetails | None) -> EmailDetailsResponse | None:
        if entity is None:
            return None

        return EmailDetailsResponse(
            primaryEmail=entity.primary_email,
            secondaryEmail=entity.secondary_email,
            backupEmail=entity.backup_email
        )
