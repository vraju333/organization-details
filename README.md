# organization-details

Simple FastAPI + SQLAlchemy sample project created for CodeIntelligence testing.

## Main domain
- Organization
- Person
- Address
- EmailDetails

## Main layers
- Controller/Router
- Service
- Mapper
- Repository
- SQLAlchemy models
- Pydantic request/response schemas

## Run

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python -m uvicorn main:app --reload
```

Swagger:
- http://127.0.0.1:8000/docs

## Main endpoints

### Organizations
- POST `/api/organizations`
- GET `/api/organizations/{organization_id}`
- PUT `/api/organizations/{organization_id}`
- DELETE `/api/organizations/{organization_id}`

### Person child operations
- POST `/api/organizations/{organization_id}/persons`
- PUT `/api/organizations/{organization_id}/persons/{person_id}`
- DELETE `/api/organizations/{organization_id}/persons/{person_id}`

### Email updates
- PATCH `/api/organizations/{organization_id}/persons/{person_id}/email`

### Address updates
- PATCH `/api/organizations/{organization_id}/persons/{person_id}/address`

## Example create organization

```json
{
  "organizationCode": "ORG100",
  "organizationName": "Acme Technologies",
  "industry": "Software",
  "persons": [
    {
      "firstName": "Raju",
      "lastName": "Kumar",
      "role": "Manager",
      "emailDetails": {
        "primaryEmail": "raju@acme.com",
        "secondaryEmail": "raju.alt@acme.com"
      },
      "address": {
        "line1": "10 Main Street",
        "line2": "Madhapur",
        "city": "Hyderabad",
        "state": "Telangana",
        "postalCode": "500081"
      }
    }
  ]
}
```
