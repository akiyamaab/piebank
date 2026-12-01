from pathlib import Path
import os
from dotenv import load_dotenv


BASE_DIR = Path(__file__).resolve().parents[2]

# Database
DB_NAME = "database.db"
DB_PATH = os.path.join(BASE_DIR, DB_NAME)
DATABASE_URL = f"sqlite:///{DB_PATH}"

# JWT
load_dotenv(BASE_DIR / '.env')
SECRET_KEY = os.getenv('SECRET_KEY')
if not SECRET_KEY:
	raise RuntimeError("SECRET_KEY is not set in .env")
ALGORITHM = 'HS256'

#
INITIAL_BALANCE = 10000

# Logger
LOG_NAME = os.getenv("LOG_NAME", "piebank.log")
LOG_PATH = os.path.join(BASE_DIR, LOG_NAME)
