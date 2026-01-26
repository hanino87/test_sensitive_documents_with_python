# tests/test_masking.py
from docx import Document
from engine.mask_engine import MaskEngine
from blacklist.rule import BlacklistRule
from blacklist.loader import load_blacklist

def print_masked_document(title: str, words: list[str]):
    """
    Print the masked document for visual inspection.
    Only masked output is printed; secrets are never revealed.
    """
    print("=" * 60) # means print a line of 60 equal signs
    print(title)
    print("-" * 60) # means print a line of 60 hyphens means print a line of 60 hyphens
    print(" ".join(words)) # join means concatenate the list of words into a single string with spaces in between
    print("=" * 60)

def test_document_masking_with_secrets_words_and_none_digits(tmp_path):
    """
    Document contains secret words in mixed case with punctuation, plus digits.
    Ensures MaskEngine correctly masks all blacklist words, ignoring case and punctuation.
    """

    blacklist_words = load_blacklist()  # e.g., ["password", "secret", "token"]
    engine = MaskEngine([BlacklistRule(blacklist_words)])

    # Create a temporary docx with secret words in multiple cases and punctuation
    doc_path = tmp_path / "with_secrets.docx"
    doc = Document()
    
    # Add a paragraph with secret words in various cases and punctuation for diffrent scenarios for testing

    paragraph_text = " ".join([
        f"{blacklist_words[0]}.",            # lowercase + period for the first word
        f"{blacklist_words[2].upper()},",    # uppercase + comma for the second word
        f"{blacklist_words[3].capitalize()}!", # capitalized + exclamation for the third word
        "12345"                               # numbers for testing
    ])
    doc.add_paragraph(paragraph_text)
    doc.save(doc_path)

    # Read document back
    doc = Document(doc_path)
    words = [w for p in doc.paragraphs for w in p.text.split()]

    # Mask the words
    masked_words, findings = engine.process(words)

    # 🔐 Ensure secret words are masked regardless of case/punctuation
    for original, masked, _ in findings:
        assert len(original) == len(masked)
        for o_c, m_c in zip(original, masked): # o_c = original char, m_c = masked char zip means iterate over both strings in parallel
            if o_c.isalnum(): # isalnum checks if originalcharacter is letter or digit
                assert m_c == "*"  # letters/digits must be masked
            else:
                assert m_c == o_c  # punctuation remains unchanged

    # ✅ Print only the masked document — safe
    print_masked_document("MASKED DOCUMENT — ROBUST SECRETS TEST", masked_words)
    
    # 🔹 Extra assert: there should be masked words found
    assert len(findings) > 0 # findings should not be empty because there are secret words

def test_document_masking_without_any_secret_words(tmp_path):
    """
    Test masking on a document that does not contain secret words.
    Ensures safe words remain unchanged.
    """

    blacklist_words = load_blacklist() # Load blacklist words
    rule = BlacklistRule(blacklist_words) # Create BlacklistRule instance with blacklist word as paarameter
    engine = MaskEngine([rule]) # Initialize MaskEngine with the blacklist rule with rule as parameter

    safe_text = "This document contains only safe public information."
    doc_path = tmp_path / "without_secrets.docx"
    doc = Document()
    doc.add_paragraph(safe_text)
    doc.save(doc_path)

    # Read document
    doc = Document(doc_path)
    words = [word for p in doc.paragraphs for word in p.text.split()]

    # Process masking
    masked_words, findings = engine.process(words)

    # Safe words unchanged
    assert masked_words == words

    # ✅ Verification print: no words are masked
    print("=" * 60)
    print("MASKED DOCUMENT — NO SECRETS (SAFE VERIFICATION)")
    print("-" * 60)
    print(" ".join(masked_words))
    print("Number of masked words found:", len(findings))  # should be 0
    print("=" * 60)

    # 🔹 Extra assert: findings should be empty
    assert len(findings) == 0 # no findings expected beacuse no secret words


"""
🧪 Test to be implemented in the project 

1. Test masking on a document containing both secret and safe words.
2. Test an empty document and nothging to mask.
3. Test a document with only punctuation and special characters.

More test cases can be added as needed.
"""

### --- Test masking on a document containing both secret and safe words --- ### 

# def test_document_masking_mixed_words(tmp_path):
#     """
#     Test masking on a document containing both secret and safe words.
#     Ensures secrets are masked (case/punctuation insensitive) and safe words remain.
#     """

#     blacklist_words = load_blacklist()
#     rule = BlacklistRule(blacklist_words)
#     engine = MaskEngine([rule])

#     mixed_text = f"This document contains {blacklist_words[0].upper()}! {blacklist_words[1]} and some safe info."
#     doc_path = tmp_path / "mixed_secrets.docx"
#     doc = Document()
#     doc.add_paragraph(mixed_text)
#     doc.save(doc_path)

#     doc = Document(doc_path)
#     words = [word for p in doc.paragraphs for word in p.text.split()]

#     masked_words, _ = engine.process(words)

#     # Check secrets masked
#     for secret in blacklist_words:
#         secret_sanitized = sanitize_word(secret)
#         for masked_word in masked_words:
#             assert sanitize_word(masked_word) != secret_sanitized
#         masked_form = "*" * len(secret)
#         found_masked = any(masked_word.strip(string.punctuation) == masked_form for masked_word in masked_words)
#         assert found_masked

#     # Safe words remain
#     safe_words = ["This", "document", "contains", "and", "some", "safe", "info"]
#     for word in safe_words:
#         found = any(sanitize_word(word) == sanitize_word(mw) for mw in masked_words)
#         assert found
