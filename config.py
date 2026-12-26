import os
from dotenv import load_dotenv

# Load environment variables from .env
load_dotenv()

# Gemini API Key
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

if not GEMINI_API_KEY:
    raise ValueError(
        "GEMINI_API_KEY not found. Please check your .env file."
    )

# Gemini Model
GEMINI_MODEL = "gemini-3.5-flash-lite"

# Google OAuth credentials
GOOGLE_CREDENTIALS_FILE = "credentials/credentials.json"

# OAuth token file (created automatically after login)
GOOGLE_TOKEN_FILE = "token.json"

# YouTube transcript settings
MAX_TRANSCRIPT_LENGTH = 100000

print("Configuration loaded successfully!")
