# # This file contains helper functions to upload a file to GitHub
# # by using the local Git command-line tool.

# import subprocess  # Allows us to run Git commands
# import os          # Used to work with file paths

# def upload_to_github(file_path, commit_message="Add masked document"):
#     """
#     Add the given file to Git, commit it, and push it to GitHub.

#     This function assumes:
#     - The project folder is already a Git repository.
#     - Git is configured with credentials (SSH key or token).
#     """

#     # Determine the repository root folder by going one level up from the file path
#     repo_path = os.path.dirname(os.path.dirname(file_path))

#     # Stage (add) the file to the next commit
#     subprocess.run(["git", "add", file_path], cwd=repo_path, check=True)

#     # Create a commit with the given message
#     subprocess.run(["git", "commit", "-m", commit_message], cwd=repo_path, check=True)

#     # Push the commit to the remote repository (e.g., GitHub)
#     subprocess.run(["git", "push"], cwd=repo_path, check=True)
#     print(f"Uploaded {file_path} to GitHub with message: '{commit_message}'")