from docx import Document

# Function that reads a Word document and returns a list of (word, formatting).
def load_document(path):
    doc = Document(path)

    # This list will store all words with their formatting.
    words_with_formatting = []

    # Loop through all paragraphs in the document.
    for paragraph in doc.paragraphs:

        # Each paragraph contains "runs" = text with the same style.
        for run in paragraph.runs:

            # Extract color and italic style.
            formatting = {
                "color": run.font.color.rgb.__str__() if run.font.color else "black",
                "italic": run.italic
            }

            # Split the run text into individual words.
            for word in run.text.split():
                # Add the word and its formatting to the list.
                words_with_formatting.append((word, formatting))

    return words_with_formatting
