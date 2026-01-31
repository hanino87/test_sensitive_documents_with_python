from pathlib import Path
from docx import Document
from engine.mask_engine import MaskEngine
from blacklist.rule import BlacklistRule
from blacklist.loader import load_blacklist

# ============================================================
# External folder for saving masked documents (safe only)
# ============================================================

EXTERNAL_OUTPUT_DIR = Path.home() / "Desktop" / "masking_test_outputs" # save to Desktop/masking_test_outputs safe way so secrets are not exposed
EXTERNAL_OUTPUT_DIR.mkdir(exist_ok=True)

def save_masked_doc_for_manual_review(filename: str, masked_words: list[str]):
    """
    Saves ONLY the masked output to an external folder for manual inspection.
    This is always safe because secrets are already masked.
    """
    doc = Document()
    doc.add_paragraph(" ".join(masked_words))
    output_path = EXTERNAL_OUTPUT_DIR / filename
    doc.save(output_path)
    print(f"[Manual Review] Masked document saved to: {output_path}")


# ============================================================
# Helper for printing masked output in terminal
# ============================================================

def print_masked_document(title: str, words: list[str]):
    """
    Print the masked document for visual inspection.
    Only masked output is printed; secrets are never revealed.
    """
    print("=" * 60)
    print(title)
    print("-" * 60)
    print(" ".join(words))
    print("=" * 60)


# ============================================================
# TEST 1 — Document with secrets, punctuation, digits
# ============================================================

def test_document_masking_with_secrets_words_and_none_digits(tmp_path: Path):
    """
    Document contains secret words in mixed case with punctuation, plus digits.
    Ensures MaskEngine correctly masks all blacklist words, ignoring case and punctuation.
    """

    blacklist_words = load_blacklist()
    engine = MaskEngine([BlacklistRule(blacklist_words)])

    # Create temporary docx
    doc_path = tmp_path / "with_secrets.docx"
    doc = Document()

    paragraph_text = " ".join([
        f"{blacklist_words[0]}.", # test with punctuation secret word masked
        f"{blacklist_words[2].upper()},", # test with uppercase secret word masked
        f"{blacklist_words[3].capitalize()}!", # test with capitalized secret word masked
        f"{blacklist_words[1]}?", # test with another secret word masked
        "12345"
    ])
    doc.add_paragraph(paragraph_text) # add paragraph with secrets and digits paragraph means a block of text in the document
    doc.save(doc_path)

    # Read back
    doc = Document(doc_path)
    words = [w for p in doc.paragraphs for w in p.text.split()]

    # Mask
    masked_words, findings = engine.process(words)

    # Validate masking
    for original, masked, _ in findings:
        assert len(original) == len(masked)
        for o_c, m_c in zip(original, masked):
            if o_c.isalnum():
                assert m_c == "*"
            else:
                assert m_c == o_c

    # Print masked output
    print_masked_document("MASKED DOCUMENT — ROBUST SECRETS TEST", masked_words)

    # Save masked doc externally
    save_masked_doc_for_manual_review("with_secrets_masked.docx", masked_words)

    # Ensure secrets were found
    assert len(findings) > 0


# ============================================================
# TEST 2 — Document with no secret words
# ============================================================

def test_document_masking_without_any_secret_words(tmp_path: Path):
    """
    Test masking on a document that does not contain secret words.
    Ensures safe words remain unchanged.
    """

    blacklist_words = load_blacklist()
    engine = MaskEngine([BlacklistRule(blacklist_words)])

    safe_text = "This document contains only safe public information."
    doc_path = tmp_path / "without_secrets.docx"

    doc = Document()
    doc.add_paragraph(safe_text)
    doc.save(doc_path)

    # Read back
    doc = Document(doc_path)
    words = [w for p in doc.paragraphs for w in p.text.split()]

    # Mask
    masked_words, findings = engine.process(words)

    # Should be unchanged
    assert masked_words == words

    # Print verification
    print("=" * 60)
    print("MASKED DOCUMENT — NO SECRETS (SAFE VERIFICATION)")
    print("-" * 60)
    print(" ".join(masked_words))
    print("Number of masked words found:", len(findings))
    print("=" * 60)

    # Save masked doc externally
    save_masked_doc_for_manual_review("without_secrets_masked.docx", masked_words)

    # No findings expected
    assert len(findings) == 0



def test_document_masking_mixed_words(tmp_path: Path):
    """
    Test masking on a document containing both secret and safe words.
    Ensures secrets are masked (case/punctuation insensitive) and safe words remain.
    """

    blacklist_words = load_blacklist()
    rule = BlacklistRule(blacklist_words)
    engine = MaskEngine([rule])

    mixed_text = (
        f"This document contains {blacklist_words[0].upper()}! "
        f"{blacklist_words[1]} and some safe info."
    )

    doc_path = tmp_path / "mixed_secrets_withs_safe_words.docx"
    doc = Document()
    doc.add_paragraph(mixed_text)
    doc.save(doc_path)

    # Read back
    doc = Document(doc_path)
    words = [word for p in doc.paragraphs for word in p.text.split()]

    masked_words, _ = engine.process(words)

    # ---------------------------------------------------------
    # SECRET WORDS MUST BE MASKED
    # ---------------------------------------------------------
    
    secrets_in_doc = [blacklist_words[0], blacklist_words[1]] # secrets present in the document not looping through all blacklist words avoid false positives

    for secret in secrets_in_doc:
     secret_lower = secret.lower()

    # Ensure no masked word still contains the secret
    for masked_word in masked_words:
        assert secret_lower not in masked_word.lower()

    # Ensure masked form exists
    masked_form = "*" * len(secret)
    found_masked = any(
        masked_word.strip(".,!?;:").lower() == masked_form.lower()
        for masked_word in masked_words
    )

    assert found_masked

    # ---------------------------------------------------------
    # SAFE WORDS MUST REMAIN
    # ---------------------------------------------------------
    safe_words = ["This", "document", "contains", "and", "some", "safe", "info"]

    for word in safe_words:
        word_lower = word.lower()
        found = any(
            masked_word.strip(".,!?;:").lower() == word_lower
            for masked_word in masked_words
        )
        assert found
    
    
    # Print masked output
    print_masked_document("MASKED DOCUMENT — ROBUST SECRETS TEST", masked_words)
    
    # Save masked doc externally 
    save_masked_doc_for_manual_review("mixed_secrets_withs_safe_words.docx", masked_words)


