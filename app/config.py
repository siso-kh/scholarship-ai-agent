from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    PROJECT_NAME: str = "Scholarship AI Agent"
    
    MONGODB_USERNAME: str
    MONGODB_PASSWORD: str
    MONGODB_URI: str
    
    NARA_API_KEY: str
    NARA_BASE_URL: str

    OPENROUTER_API_KEY: str
    OPENROUTER_BASE_URL: str 

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

settings = Settings()
