import os
from dotenv import load_dotenv

load_dotenv()


class Settings:
    APP_NAME = os.getenv("APP_NAME", "OrganizationDetails")
    DATABASE_URL = os.getenv(
        "DATABASE_URL",
        "sqlite:///./organization_details.db"
    )


settings = Settings()
