import os

def test_setup_md_exists():
    """Test that SETUP.md exists in the repository root."""
    assert os.path.isfile("SETUP.md"), "SETUP.md file does not exist in the repository root."

def test_setup_md_content():
    """Test that SETUP.md contains the required sections and instructions."""
    with open("SETUP.md", "r") as file:
        content = file.read()

    # Check for the presence of key sections
    assert "# Project Setup Guide" in content, "SETUP.md is missing the 'Project Setup Guide' section."
    assert "## Prerequisites" in content, "SETUP.md is missing the 'Prerequisites' section."
    assert "## Installation Steps" in content, "SETUP.md is missing the 'Installation Steps' section."
    assert "## Running the Project Locally" in content, "SETUP.md is missing the 'Running the Project Locally' section."

    # Check for specific instructions
    assert "git clone" in content, "SETUP.md is missing the 'git clone' command."
    assert "npm install" in content or "yarn install" in content, "SETUP.md is missing dependency installation instructions."
    assert "npm start" in content or "yarn start" in content, "SETUP.md is missing instructions to start the development server."
    assert "http://localhost:3000" in content, "SETUP.md is missing the localhost URL for accessing the project."