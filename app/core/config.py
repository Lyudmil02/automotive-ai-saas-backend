from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    APP_ENV: str = "local"
    DATABASE_URL: str = "sqlite+aiosqlite:///./app.db"

    JWT_SECRET: str = "changeme"
    JWT_ALGORITHM: str = "HS256"
    OPENAI_API_KEY: str

    class Config:
        env_file = ".env"


settings = Settings()
