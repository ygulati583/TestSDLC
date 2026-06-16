import os

def test_contributing_file_exists():
    """Test that the CONTRIBUTING.md file exists in the repository root."""
    assert os.path.isfile("CONTRIBUTING.md"), "CONTRIBUTING.md file does not exist in the repository root."

def test_contributing_file_content():
    """Test that the CONTRIBUTING.md file contains the required sections."""
    with open("CONTRIBUTING.md", "r") as file:
        content = file.read()

    # Check for the presence of key sections
    assert "## How to Contribute" in content, "'How to Contribute' section is missing."
    assert "### 1. Submitting Issues" in content, "'Submitting Issues' subsection is missing."
    assert "### 2. Creating Pull Requests" in content, "'Creating Pull Requests' subsection is missing."
    assert "### 3. Coding Standards" in content, "'Coding Standards' subsection is missing."
    assert "### 4. Code of Conduct" in content, "'Code of Conduct' subsection is missing."

    # Check for specific instructions
    assert "Before submitting a new issue" in content, "Instructions for checking existing issues are missing."
    assert "Fork the repository and create your branch from `main`." in content, "Instructions for forking and branching are missing."
    assert "Follow the existing code style and conventions in the project." in content, "Instructions for following coding standards are missing."
    assert "Be respectful and considerate in all interactions." in content, "Code of Conduct guidelines are missing."