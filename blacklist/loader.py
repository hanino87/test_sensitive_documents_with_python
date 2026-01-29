# This file is responsible for loading the secret words (blacklist)
# from an environment file (.env) that is NOT committed to GitHub.

from ast import Load
import os  # Provides access to environment variables and OS functions
from dotenv import load_dotenv  # Helper to load variables from a .env file
from pathlib import Path # For handling filesystem paths


# Load variables from the .env file into the environment
# Determine the base directory (two levels up from this file)
BASE_DIR = Path(__file__).parent.parent  # project root variable that points to test_sensitive_documents_with_python folder
load_dotenv(BASE_DIR / '.env')

def load_blacklist():
    base_words = set()

    # Load from .env
    env_words = os.getenv("BLACKLIST", "")
    for w in env_words.split(","):
        if w.strip():
            base_words.add(w.strip())

    # Build absolute path to user_blacklist.txt in project root
    user_blacklist_path = BASE_DIR / "user_blacklist.txt"

    # Load user-added secrets
    if user_blacklist_path.exists():
        with open(user_blacklist_path, "r", encoding="utf-8") as f:
            for line in f:
                word = line.strip()
                if word:
                    base_words.add(word)

    return list(base_words)