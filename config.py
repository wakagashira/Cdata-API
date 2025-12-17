import os
from dotenv import load_dotenv

load_dotenv()

BASE_URL = os.getenv("CDATA_BASE_URL")
USERNAME = os.getenv("CDATA_USERNAME")
PASSWORD = os.getenv("CDATA_PASSWORD")
EXPORT_DIR = os.getenv("EXPORT_DIR", "exports")

if not BASE_URL or not USERNAME or not PASSWORD:
    raise RuntimeError("Missing required CData Sync environment variables")

AUTH = (USERNAME, PASSWORD)

HEADERS = {
    "Accept": "application/json"
}
