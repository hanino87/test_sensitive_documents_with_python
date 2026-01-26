# This file is responsible for loading the secret words (blacklist)
# from an environment file (.env) that is NOT committed to GitHub.

import os  # Provides access to environment variables and OS functions
from dotenv import load_dotenv  # Helper to load variables from a .env file
from pathlib import Path # For handling filesystem paths


# Load variables from the .env file into the environment
# Determine the base directory (two levels up from this file)
BASE_DIR = Path(__file__).parent.parent  # project root
load_dotenv(BASE_DIR / '.env')

def load_blacklist():
    """
    Load the blacklist words from the environment variable BLACKLIST_WORDS.
    Returns a list of lowercase words.
    """
    # Read the environment variable BLACKLIST, default to empty string if missing
    raw = os.getenv("BLACKLIST", "")
    # Split the string on commas, strip spaces, convert to lowercase, and filter out empty entries
    return [w.strip().lower() for w in raw.split(",") if w.strip()]

