# This file is a simple entry point to start the web GUI.
# You can run it with: python run_gui.py run if you have Flask installed.
# run it with `python run_gui.py`and from the folder `test_sensitive_documents_with_python`

from gui.app import app  # Import the Flask app from gui/app.py

if __name__ == "__main__":
    # Start the web server in debug mode (for development)
    app.run(debug=True)
