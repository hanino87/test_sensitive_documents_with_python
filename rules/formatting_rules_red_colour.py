from .base_rules import Rule

class RedTextRule(Rule):
    """
    Masks any word that is red in the Word document,
    supporting RGB and ARGB formats.
    """

    def applies(self, word, formatting):
        color = formatting.get("color")

        if not color:
            return False

        # Normalize to uppercase
        color = color.upper()

        # If ARGB (8 chars), strip alpha channel
        if len(color) == 8:
            color = color[2:]  # keep last 6 chars (RGB)

        # If still not 6 chars, ignore
        if len(color) != 6:
            return False

        # Extract RGB channels
        r = int(color[0:2], 16)
        g = int(color[2:4], 16)
        b = int(color[4:6], 16)

        # Red dominance rule