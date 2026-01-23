from .base_rules import Rule

# Rule that masks words that appear in a blacklist.
class BlacklistRule(Rule):

    def __init__(self, blacklist):
        # Convert all words to lowercase so "SECRET" and "secret" match.
        self.blacklist = set(w.lower() for w in blacklist)

    def applies(self, word, formatting):
        # Return True if the word is in the blacklist.
        return word.lower() in self.blacklist
