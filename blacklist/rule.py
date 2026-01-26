import string # For string manipulation, including punctuation

class BlacklistRule:
    """
    Masks any word in the blacklist (case-insensitive),
    ignoring leading/trailing punctuation.
    """
    def __init__(self, blacklist):
        self.blacklist = set(w.lower() for w in blacklist)

    def applies(self, word: str) -> bool:
        # Strip punctuation from both ends
        cleaned = word.strip(string.punctuation).lower()
        # Normalize to lowercase so if blacklist is uppercase then it still matches
        return cleaned in self.blacklist
