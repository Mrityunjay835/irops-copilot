import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

class Settings:
    # database connection string, e.g.
    DATABASE_URL: str = os.getenv("DATABASE_URL", "sqlite:///./irops.db")

    # GROQ API key and model settings
    GROQ_API_KEY: str = os.getenv("GROQ_API_KEY", "")
    MODEL_NAME: str = os.getenv("MODEL_NAME", "llama-3.3-70b-versatile")
    ENVIRONMENT: str = os.getenv("ENVIRONMENT", "development")
    TEMPERATURE: float = float(os.getenv("TEMPERATURE", 0.3))

settings = Settings()