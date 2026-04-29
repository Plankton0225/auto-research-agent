from core.llm import ask_llm
import os

def generate_requirements(parsed_info, frameworks=["pytorch", "tensorflow", "numpy", "torchvision", "scikit-learn"]):
    prompt = f"""Generate a Python requirements.txt file for the following research project.

Research Project Information:
{parsed_info}

Requirements:
1. Generate minimal, correct requirements.txt
2. Include common ML libraries (torch, tensorflow, numpy, scikit-learn, etc.)
3. Specify version ranges where appropriate
4. Only include essential dependencies
5. No redundant packages

Return ONLY the requirements.txt content (no markdown formatting)."""

    content = ask_llm(prompt)
    return content.strip()

def generate_dockerfile(parsed_info, base_image="python:3.9-slim"):
    prompt = f"""Generate a Dockerfile for the following research project.

Research Project Information:
{parsed_info}

Requirements:
1. Use {base_image} as base image
2. Install Python dependencies from requirements.txt
3. Include basic setup (working directory, copying code)
4. Set appropriate environment variables
5. Keep the Dockerfile minimal and efficient

Return ONLY the Dockerfile content (no markdown formatting)."""

    content = ask_llm(prompt)
    return content.strip()

def check_dependency_conflicts(parsed_info, current_reqs=""):
    prompt = f"""Analyze the following research project and check for potential dependency conflicts.

Research Project Information:
{parsed_info}

Current Requirements (if any):
{current_reqs}

Tasks:
1. Identify potential dependency conflicts
2. Suggest version ranges that would work together
3. List any missing critical dependencies
4. Return a structured analysis with:
   - List of dependencies
   - Conflicts found (if any)
   - Recommended versions
   - Additional suggestions

Return as a structured JSON format."""

    content = ask_llm(prompt)
    return content.strip()

def create_setup_script(parsed_info):
    prompt = f"""Create a setup.py file for the following research project.

Research Project Information:
{parsed_info}

Requirements:
1. Standard Python package structure
2. Include setup.py for installation
3. Add metadata (name, version, description)
4. Include any necessary dependencies
5. Keep it simple and functional

Return ONLY the setup.py content (no markdown formatting)."""

    content = ask_llm(prompt)
    return content.strip()
