# This file defines the web-based graphical user interface (GUI).
# Users can upload a Word document, see a masked preview,
# and (optionally) push the masked document to GitHub.

from flask import Flask, render_template, request, redirect, url_for # Flask web framework components
from docx import Document # Library to read/write Word (.docx) files
from io import BytesIO # Allows us to treat bytes as a file
import os  # Used for file paths and folder creation

from blacklist.loader import load_blacklist # Load secret words from .env
from blacklist.rule import BlacklistRule  # Rule that checks if a word is secret
from engine.mask_engine import MaskEngine # Engine that masks words
# from gui.git_uploader import upload_to_github # Helper to push files to GitHub

# Create the Flask application
app = Flask(__name__, template_folder="templates")

### --- Have to fix so just saved files go to safe docs folder --- ### 

# Folder where we will save masked documents that are ready for GitHub
UPLOAD_FOLDER = "safe_docs"
# Make sure the folder exists
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

### --- Have to fix so just saved files go to safe docs folder --- ### 

# ---------------------------------------------------------
# AI AGENT LOGIC
# ---------------------------------------------------------
# This function receives a message from the user and returns
# a response from the simple rule‑based AI assistant.
# You can expand this later into a real LLM-powered agent.

def handle_agent_message(message: str) -> str:
    # Convert message to lowercase for easier matching
    msg = message.lower()

    # If the user asks about adding secret words
    if "add" in msg or "lägg till" in msg:
        return "To add a secret word, type it in the field above."

    # If the user asks why something was masked
    if "why" in msg or "varför" in msg:
        return "Words are masked when they match the blacklist or are detected as sensitive by the rules."

    # If the user asks how the system works
    if "how" in msg or "hur funkar" in msg:
        return "I can help you understand how masking works and how to add secret words."

    # If the user asks for help
    if "help" in msg or "hjälp" in msg:
        return "I can guide you through masking, security, and blacklist management."

    # Default fallback response
    return "I didn't fully understand. You can ask about masking, security, or how to add secret words."


def mask_docx_file(file_storage):
    """
    Take an uploaded Word file, mask all secret words,
    and return:
    - masked_paragraphs: list of masked paragraph texts (for preview)
    - findings_summary: list of where masking happened
    - doc: the modified Document object (so we can save it)
    """

    # Read the uploaded file into memory as bytes
    data = file_storage.read()

    # Create a Document object from the bytes
    doc = Document(BytesIO(data))

    # Load the blacklist from .env
    blacklist = load_blacklist()

    # Create a rule that uses the blacklist
    rule = BlacklistRule(blacklist)

    # Create the masking engine with our rule
    engine = MaskEngine([rule])

    # This will hold the masked text for each paragraph (for preview)
    masked_paragraphs = []

    # This will hold information about where masking happened
    findings_summary = []

    # Loop over each paragraph in the document, with its index
    for p_idx, paragraph in enumerate(doc.paragraphs):
        # Split the paragraph text into words (simple split on spaces)
        words = paragraph.text.split()

        # Run the masking engine on the list of words
        masked_words, findings = engine.process(words)

        # Join the masked words back into a single string for this paragraph
        masked_text = " ".join(masked_words)

        # Update the paragraph text in the Document object to the masked version
        paragraph.text = masked_text

        # Add the masked paragraph text to our preview list
        masked_paragraphs.append(masked_text)

        # For each finding (masked word), add a summary entry
        for orig, masked, idx in findings:
            findings_summary.append({
                "paragraph": p_idx + 1,   # Human-friendly paragraph number (start at 1)
                "masked": masked,         # The masked form (e.g., "******")
                "word_index": idx + 1     # Human-friendly word index (start at 1)
                # We do NOT include the original word here to avoid showing secrets
            })

    # Return the masked paragraphs, the findings, and the modified Document
    return masked_paragraphs, findings_summary, doc

@app.route("/welcome")
def welcome():
    return "Welcome to the Sensitive Document Masking App!"


@app.route("/homepage", methods=["GET", "POST"]) ## New route for homepage with methods GET and POST
def index():
    """
    This is the main page of the web app.

    - On GET: show the upload form.
    - On POST: process the uploaded document and show the masked preview.
    """

    # Default values: nothing to show yet
    masked_paragraphs = None
    findings = None
    saved_file_path = None

    # If the user submitted the form (uploaded a file)
    if request.method == "POST":
        # Get the uploaded file from the form field named "docfile"
        file = request.files.get("docfile")

        # Check that a file was uploaded and that it has a .docx extension
        if file and file.filename.endswith(".docx"):
            # Mask the document and get the results
            masked_paragraphs, findings, doc = mask_docx_file(file)

            # Build a path where we will save the masked document
            saved_file_path = os.path.join(UPLOAD_FOLDER, file.filename)

            # Save the masked document to disk
            doc.save(saved_file_path)
    
    # Create a variable indicating if the document is safe (no findings) findings_summary = []
    document_is_safe = findings is not None and len(findings) == 0
    # Render the HTML template and pass the data to it
    return render_template(
        "homepage.html",
        masked_paragraphs=masked_paragraphs,
        findings=findings,
        saved_file_path=saved_file_path, 
        document_is_safe=document_is_safe
    )
 
@app.route("/add-secret", methods=["GET", "POST"])
def add_secret():
    success = False

    if request.method == "POST":
        secret_word = request.form.get("secret_word", "").strip()

        if secret_word:
            # Save the secret word
            with open("user_blacklist.txt", "a", encoding="utf-8") as f:
                f.write(secret_word + "\n")

            success = True  # Tell the template to show a success message

    return render_template("add_secret.html", success=success)


"""
ROUTE: AI AGENT
---------------------------------------------------------
This route receives the user's message from the AI panel
in add_secret.html. It sends the message to the AI logic
and then re-renders the same page with the agent's reply.
"""

@app.route("/agent", methods=["POST"])
def agent():
    # Get the user's message from the form
    user_message = request.form.get("user_message", "")

    # Process the message using the AI logic
    response = handle_agent_message(user_message)

    # Render add_secret.html again, now including the AI response
    return render_template(
        "add_secret.html",
        agent_response=response
    )



# @app.route("/upload_to_github", methods=["POST"])
# def upload_to_github_route():
#     
#     This route is called when the user clicks the "Upload to GitHub" button.

#     It receives the path to the masked document and calls the helper
#     function to commit and push it to GitHub.
#     """

#     # Get the file path from the hidden form field
#     file_path = request.form.get("file_path")

#     # Call the helper function to upload the file to GitHub
#     upload_to_github(file_path)

#     # Return a simple confirmation message
#     return "Uploaded to GitHub!"
