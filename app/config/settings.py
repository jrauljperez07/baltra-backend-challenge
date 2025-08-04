from pydantic_settings import BaseSettings
from pydantic import Field

class Settings(BaseSettings):
    """Settings for the application."""
    APP_NAME:               str = "Baltra Backend Challenge"
    APP_VERSION:            str = "1.0.0"
    APP_DESCRIPTION:        str = "Baltra Backend Challenge API > Jesus Raul Jimenez Perez"

    DEBUG:                  bool = True

    AWS_ACCESS_KEY_ID:      str = Field(..., env="AWS_ACCESS_KEY_ID")
    AWS_SECRET_ACCESS_KEY:  str = Field(..., env="AWS_SECRET_ACCESS_KEY")
    AWS_REGION:             str = Field(..., env="AWS_REGION")
    BEDROCK_MODEL_ID:       str = Field(..., env="BEDROCK_MODEL_ID")

    POSTGRES_USER:          str = Field(..., env="POSTGRES_USER")
    POSTGRES_PASSWORD:      str = Field(..., env="POSTGRES_PASSWORD")
    POSTGRES_DB:            str = Field(..., env="POSTGRES_DB")
    POSTGRES_HOST:          str = Field(..., env="POSTGRES_HOST")
    POSTGRES_PORT:          int = Field(..., env="POSTGRES_PORT")

    CELERY_BROKER_URL:      str = Field(..., env="CELERY_BROKER_URL")
    CELERY_BACKEND_URL:     str = Field(..., env="CELERY_BACKEND_URL")

    WHATSAPP_ACCESS_TOKEN:  str = Field(..., env="WHATSAPP_ACCESS_TOKEN")
    WHATSAPP_PHONE_NUMBER_ID: str = Field(..., env="WHATSAPP_PHONE_NUMBER_ID")


    class Config:
        env_file = ".env"

settings = Settings()
