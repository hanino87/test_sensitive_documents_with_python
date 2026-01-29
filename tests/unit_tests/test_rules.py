from blacklist.loader import load_blacklist
from blacklist.rule import BlacklistRule

### --- Unit tests for BlacklistRule --- ###

def test_blacklist_rule_matches_secret_words():
    """
    Test that the rule correctly identifies secret words.
    The secret words are loaded from .env and never written in this file.
    """

    # Load secret words from .env (never printed)
    blacklist = load_blacklist()
    rule = BlacklistRule(blacklist)

    # For each secret word, verify that the rule matches it
    for secret in blacklist:
        assert rule.applies(secret)
        assert rule.applies(secret.upper())  # Case-insensitive check


def test_blacklist_rule_ignores_safe_words():
    """
    Test that the rule does NOT match safe words.
    These safe words are generic and contain no secrets.
    """

    blacklist = load_blacklist()
    rule = BlacklistRule(blacklist)

    safe_words = ["hello", "public", "information", "safe", "document"]

    for word in safe_words:
        assert not rule.applies(word)
