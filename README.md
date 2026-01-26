# test_sensitive_documents_with_python
This project is to test sensitive documents in a Python test framework. 

---

# 🧠 Key Takeaways

🧠 Key Takeaways
1. Masking by Color is Risky

Colors have many shades: light red, dark red, pinkish red, orange-red, etc.
RGB/ARGB codes differ, even if humans see “red.”
Relying on color for masking can miss important variations.
Implementing color logic adds complexity and increases the risk of missing sensitive content.

Tip: You can use color (like red) as a signal for human review. A human can then decide whether the word should be added to the blacklist or not.

2. Masking by Words is Safer
Words are explicit and unambiguous.
Use a blacklist in .env (e.g., secret,password,token).
Easier to maintain and less likely to miss sensitive information.
Avoids edge cases where color detection fails.

Case-insensitive matching is critical

Always consider both lowercase and uppercase letters when checking words:
"password" in your blacklist should also match "Password", "PASSWORD", "PaSsWoRd", etc.
Strip surrounding punctuation before matching (Secret., TOKEN!) to ensure consistent masking.

✅ Conclusion: 

For sensitive document scanning, mask by words instead of colors. Colors can be used for visual cues, but the masking logic should rely on explicit word detection.

✅You can use color (like red) as a signal for human review. A human can then decide whether the word should be added to the blacklist or not.Can be good that other user can contribute to the blacklist of secrets words. 

✅ Explicit word-based masking + case-insensitive check + punctuation stripping → safe, reliable, and maintainable.

✅ But how do you treat Emojis like 🐱, 🔥, 😊 ? 
In a context with secret document people never used Emojis. When you testing it's all about the environment that you testing in. If it's not necessary to test emojis dont was´t your time to test Emojis.



Follow this steps 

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

1. Click on the button “Choose file” and select an word document (.docx).

2. Click the button “Scan Document”
You will se:
- The whole word file 
- The words that ara masked in the word document
- Document Status: SAFE or NOT SAFE

If document is SAFE then a button is displayed for the user:
- “Upload masked document to GitHub”

- Click on the button to uppload the masked document to GitHub

👉 The original document that contains the plain text of the secret word will never been upploaded to GitHub.

## 2. Run Unit-test and systemtest 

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
