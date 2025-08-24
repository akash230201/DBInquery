"""
Configuration module for DB Inquiry application.
"""
import os
import logging
from typing import Optional
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class Config:
    """Application configuration class."""
    
    # Google AI Configuration
    GOOGLE_API_KEY: str = os.getenv("GOOGLE_API_KEY", "")
    
    # Database Configuration
    DB_USER: str = os.getenv("DB_USER", "root")
    DB_PASSWORD: str = os.getenv("DB_PASSWORD", "")
    DB_HOST: str = os.getenv("DB_HOST", "localhost")
    DB_NAME: str = os.getenv("DB_NAME", "db_tshirts")
    
    # Application Configuration
    DEBUG: bool = os.getenv("DEBUG", "False").lower() == "true"
    LOG_LEVEL: str = os.getenv("LOG_LEVEL", "INFO")
    
    # Model Configuration
    MODEL_NAME: str = "models/text-bison-001"
    MODEL_TEMPERATURE: float = 0.2
    EMBEDDING_MODEL: str = "sentence-transformers/all-MiniLM-L6-v2"
    
    # Query Configuration
    MAX_RESULTS: int = 10
    SIMILARITY_EXAMPLES: int = 2
    
    @classmethod
    def get_database_url(cls) -> str:
        """Get the database connection URL."""
        return f"mysql+pymysql://{cls.DB_USER}:{cls.DB_PASSWORD}@{cls.DB_HOST}/{cls.DB_NAME}"
    
    @classmethod
    def validate_config(cls) -> None:
        """Validate required configuration values."""
        if not cls.GOOGLE_API_KEY:
            raise ValueError("GOOGLE_API_KEY is required. Please set it in your .env file.")
        
        if not cls.DB_PASSWORD:
            logging.warning("DB_PASSWORD is not set. This may cause database connection issues.")

# Configure logging
def setup_logging() -> None:
    """Setup application logging."""
    level = getattr(logging, Config.LOG_LEVEL.upper(), logging.INFO)
    
    logging.basicConfig(
        level=level,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        handlers=[
            logging.StreamHandler(),
            logging.FileHandler('app.log')
        ]
    )

# Initialize logging
setup_logging()
logger = logging.getLogger(__name__)
