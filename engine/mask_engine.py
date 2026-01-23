
# The engine that uses rules to decide which words should be masked.
class MaskEngine:

    def __init__(self, rules):
        # "rules" is a list of rule objects.
        self.rules = rules

    # Function that replaces a word with stars, e.g. "secret" → "******".
    def mask_word(self, word):
        return "*" * len(word)

    # Main function that checks each word and masks it if needed.
    def process(self, words_with_formatting):
        result = []

        # words_with_formatting is a list of (word, formatting).
        for word, formatting in words_with_formatting:

            # Check if ANY rule says the word should be masked.
            should_mask = any(rule.applies(word, formatting) for rule in self.rules)

            # Mask the word if needed, otherwise keep it unchanged.
            result.append(self.mask_word(word) if should_mask else word)

        return result
