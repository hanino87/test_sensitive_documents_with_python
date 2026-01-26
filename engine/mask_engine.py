# engine/mask_engine.py
class MaskEngine:
    """
    The MaskEngine checks each word against a set of rules.
    If any rule says "mask this word", the word is replaced with stars
    for letters and digits, leaving punctuation intact.
    """

    def __init__(self, rules):
        # Store the list of rules (e.g., BlacklistRule instances)
        self.rules = rules

    def mask_word(self, word: str) -> str:
        """
        Replace all letters and digits in a secret word with '*', keep punctuation.
        Example: "Hannes!" -> "***********!"
        """
        return "".join("*" if c.isalnum() else c for c in word)

    def process(self, words):
        """
        Process a list of words and return:
        - masked: the list of words after masking
        - findings: a list of details about which words were masked

        findings is a list of tuples: (original_word, masked_word, index) tuple is in python a way to group multiple values together
        """
        masked = []
        findings = []

        for i, word in enumerate(words): # enumerate means get index and word
            # Check if any rule applies (rule should handle lowercase/punctuation if needed)
            if any(rule.applies(word) for rule in self.rules):
                m = self.mask_word(word)
                masked.append(m)
                findings.append((word, m, i))
            else:
                masked.append(word)

        return masked, findings
