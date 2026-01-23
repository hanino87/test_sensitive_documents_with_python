import os
from dotenv import load_dotenv
from rules.blacklist_rule import BlacklistRule
from rules.formatting_rules_red_colour import RedTextRule
from engine.document_loader import load_document
from engine.mask_engine import MaskEngine


# ---------------------------------------------------------
# 1. Load environment variables from the .env file
# ---------------------------------------------------------
load_dotenv()  # This reads the .env file in your project root

# Read the blacklist from the environment variable
# Example in .env: BLACKLIST=secret,password,classified
blacklist_raw = os.getenv("BLACKLIST", "")

# Convert the comma-separated string into a clean Python list
blacklist = [w.strip() for w in blacklist_raw.split(",") if w.strip()]


# ---------------------------------------------------------
# 2. Create the rules for masking
# ---------------------------------------------------------
rules = [
    BlacklistRule(blacklist),  # Masks words from the .env file
    RedTextRule()            # Masks red words in the Word document regardless of case
]


# ---------------------------------------------------------
# 3. Load the Word document you want to process
# ---------------------------------------------------------
document_path = "tests/test_documents/doc1.docx"  # You can change this
words = load_document(document_path)


# ---------------------------------------------------------
# 4. Run the masking engine
# ---------------------------------------------------------
engine = MaskEngine(rules)
masked_words = engine.process(words)


# ---------------------------------------------------------
# 5. Print the result
# ---------------------------------------------------------
print(" ".join(masked_words))
