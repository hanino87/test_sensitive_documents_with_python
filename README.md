# test_sensitive_documents_with_python
This project is to test sensitive documents in a Python test framework. 

---

# 🧠 Key Takeaways


## 1. Masking by Color is Risky

Colors have many shades: light red, dark red, pinkish red, orange-red, etc.
RGB/ARGB codes differ, even if humans see “red.”
Relying on color for masking can miss important variations.
Implementing color logic adds complexity and increases the risk of missing sensitive content.

Tip: You can use color (like red) as a signal for human review. A human can then decide whether the word should be added to the blacklist or not.

## 2. Masking by Words is Safer

Words are explicit and unambiguous.
Use a blacklist in .env (e.g., secret,password,token).
Easier to maintain and less likely to miss sensitive information.
Avoids edge cases where color detection fails.

Case-insensitive matching is critical

Always consider both lowercase and uppercase letters when checking words:
"password" in your blacklist should also match "Password", "PASSWORD", "PaSsWoRd", etc.
Strip surrounding punctuation before matching (Secret., TOKEN!) to ensure consistent masking.

## 3 ✅ Conclusion: 

For sensitive document scanning, mask by words instead of colors. Colors can be used for visual cues, but the masking logic should rely on explicit word detection.

✅You can use color (like red) as a signal for human review. A human can then decide whether the word should be added to the blacklist or not.Can be good that other user can contribute to the blacklist of secrets words. 

✅ Explicit word-based masking + case-insensitive check + punctuation stripping → safe, reliable, and maintainable.

✅ But how do you treat Emojis like 🐱, 🔥, 😊 ? 
In a context with secret document people never used Emojis. When you testing it's all about the environment that you testing in. If it's not necessary to test emojis dont was´t your time to test Emojis.


# Follow step to setup the project 

---

## 1. Install Python  
You need **Python 3.9+**.

Download here:  
https://www.python.org/downloads/

---

## 2. Install Visual Studio Code

You need VS Code as a code editor.

Download here:
https://code.visualstudio.com/Download

Optional but recommended:

Install the Python extension in VS Code for syntax highlighting, linting, and debugging.
Open VS Code → Extensions (⇧⌘X on Mac / Ctrl+Shift+X on Windows)
Search for Python (by Microsoft) → Click Install

---


## 3. Install pip (first-time setup)

Pip is Python’s package manager. Most modern Python installs include it, but if it’s missing, install it first.
Check if pip is already installed:

```bash
pip --version

```
If you see a version number, you’re good—skip to the virtual environment step.

Install pip (if not installed):

```bash
python -m ensurepip --upgrade

```
If that doesn’t work, use:

```bash
python -m pip install --upgrade pip
```

Verify installation: 

```bash
pip --version

```

---

## 4. Create a virtal Environment(recommended)

A virtual environment is an isolated Python workspace for your project.
It keeps your project’s Python packages and dependencies separate from the system-wide Python installation. This prevents version conflicts and ensures your project runs the same way on any machine.

Open terminal in project root and write:

```bash
python -m venv venv

```
---

## 5. Install Dependencies

Within your virtal Environment create a file named requirments.txt with the following packages: 

Flask==3.0.2 python-docx==1.1.0 python-dotenv==1.0.1 pytest==8.0.0

Then when you running the following command python will install all those 
packages in to your project. 

```bash
pip install -r requirements.txt
```
---

## 6. Optional add copilot for Visual Studio Code 

GitHub Copilot helps by suggesting code as you type, making coding faster and easier—especially for beginners learning new concepts.

1. Open Visual Studio Code.
2. Click on the Extensions icon on the left sidebar (it looks like four small squares).
3. In the search bar, type GitHub Copilot.
4. Click Install on GitHub Copilot by GitHub.
5. After installation, VS Code will ask you to sign in to GitHub—follow the prompts in your browser.
6. Once signed in, restart VS Code if needed. GitHub Copilot is now ready to use 🎉


# 🧪 Test Environment Secure and start the application 

---

## 1. 🔐 Create Secure Test Environment & 🚀 App Running

Create a .env file in the project root.
Store sensitive words only here; it will never be uploaded to GitHub or direct in your python files for testing. 

---

## 2. Start the Webbapplication

Navigate to the folder where the run_gui.py file is and run the:

```bash
python run_gui.py
```
The application will be Running on http://127.0.0.1:5000/
this is the homepage for the app

---

#  How to use the Webbapplication ▶️ and run Tests 🧪

## 1. User Guide to the application 

This application scans Word documents for sensitive information, masks secret words, and helps you safely upload sanitized files to GitHub.

## 2. 📄 How to upload a document and add your own secret words 

1. Select a Document
2. Click the “Choose File” button.
3. Select a Microsoft Word document (.docx) from your computer.
4. Add a Secret Word (Optional)
5. You can manually enter a custom secret word before scanning. Any word you add will be treated as sensitive and automatically masked during the scan.
6.Click the “Scan Document” button.The application will analyze the file and display:The full content of the Word document All detected and masked secret words
The Document Status:
✅ SAFE
❌ NOT SAFE

7. Upload to GitHub (SAFE documents only) 🚧 Note: GitHub upload functionality is currently under development.
If the document status is ✅ SAFE, an additional button appears:“Upload Masked Document to GitHub” Click the button to upload the masked version of the document.

⚠️ Important:
The original document containing unmasked (plain-text) secret words is never uploaded to GitHub. Only the sanitized, masked document is shared.


## 3. 🤖 GUI Assistant
The application includes a GUI Agent that can guide users through:
1. Type in words like scanning,secrets,adding and then you will get answers like:
How the site works
How to scan documents
How masking and safety checks function
This makes it easy for users to understand and use the platform without prior technical knowledge.

## 4. Run Unit-test and systemtest 

```bash
pytest -s -v 
```
What this command does:

1. Creates a test document containing both safe and secret words.
2. Masks all secret words in the document.
3. Displays the masking results.
4. Ensures that no secret words are accidentally leaked during execution.
5. Print the full text of each word document so the user can get an 
visual validation that the secret words has been masked succesfully. 
If the words are masked a *** will be printed out for the user. 


# Security Overview 🔐

1.  Secret words are stored only in .env.
2.  .env is included in .gitignore to prevent accidental commits.
3.   Masked documents contain no secret words.
4.   Tests never print secret words.
5.   Only masked documents may be uploaded to GitHub.
6.   This design makes it virtually impossible to accidentally commit a document containing secret words.

# Test Al AGENT 

## 1. TEST Al Promt Message 

When you working with an AI agent for example an gui agent that answer your question you have to test that if the user type in 
some words in ther question the Al promt should matched the users typed in words. 

Below is a function for test the Al agent message 

```Python 

def handle_agent_message(message: str) -> str:
    # Convert message to lowercase for easier matching
    msg = message.lower()

    # If the user asks about adding secret words then the AI message should be the following: 
    if "add" in msg or "lägg till" in msg:
        return "To add a secret word, type it in the field above."

    # If the user asks why something was masked then the AI message should be the following: 
    if "why" in msg or "varför" in msg:
        return "Words are masked when they match the blacklist or are detected as sensitive by the rules."

    # If the user asks how the system works then the AI message should be the following: 
    if "how" in msg or "hur funkar" in msg:
        return "I can help you understand how masking works and how to add secret words."

    # If the user asks for help then the AI message should be the following: 
    if "help" in msg or "hjälp" in msg:
        return "I can guide you through masking, security, and blacklist management."

    # Default fallback response if the user don't type in no words above in msg then the agent shall fallback to an default answers 
    return "I didn't fully understand. You can ask about masking, security, or how to add secret words."

```

Below is example of unit test (test every ai message piece by piece) written with stakeholder requirments with comments inside the 
unit test to track requirements to the unit tests 

```Python 
import pytest
from gui.app import handle_agent_message


def test_agent_add_secret_word_response():
    """
    Validate that the AI agent correctly guides the user when they ask
    about adding a secret word. This ensures the system meets the
    requirement for clear instructions on blacklist management.
    """
    response = handle_agent_message("How do I add a secret word?")
    print("AI response (add):", response)
    assert "add a secret word" in response.lower()


def test_agent_explains_why_masking_happens():
    """
    Validate that the AI agent explains why content is masked when the
    user asks 'why'. This ensures transparency in the masking logic,
    which is a core stakeholder requirement.
    """
    response = handle_agent_message("Why was this masked?")
    print("AI response (why):", response)
    assert "masked" in response.lower()
    assert "blacklist" in response.lower() or "sensitive" in response.lower()


def test_agent_explains_how_system_works():
    """
    Validate that the AI agent provides a clear explanation of how the
    masking system works when the user asks 'how'. This supports the
    requirement for user education and system clarity.
    """
    response = handle_agent_message("How does this system work?")
    print("AI response (how):", response)
    assert "masking" in response.lower()
    assert "add secret words" in response.lower()


def test_agent_help_request():
    """
    Validate that the AI agent offers guidance when the user explicitly
    asks for help. This ensures the agent fulfills the requirement of
    assisting users with security and masking tasks.
    """
    response = handle_agent_message("Help me please")
    print("AI response (help):", response)
    assert "guide" in response.lower() or "help" in response.lower()


def test_agent_fallback_response():
    """
    Validate that the AI agent provides a safe and informative fallback
    message when the input does not match any known intent. This ensures
    the system behaves predictably and supports users even with unclear
    queries.
    """
    response = handle_agent_message("blabla123")
    print("AI response (fallback):", response)
    assert "didn't fully understand" in response.lower()
    assert "masking" in response.lower()
