from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
OUTPUT_DIR = BASE_DIR / "output" / "qr_codes"

BASE_URL = "http://192.168.0.210:5500"

BRANCH_MAP = {
    "main": "",
    "dev": "/joseph2607-alt",
    "test": ""
}
