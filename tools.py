import json
from pathlib import Path
from typing import Dict, Any

from agents import function_tool

USER_PROFILE_FILE = "user_profile.json"

@function_tool
def read_user_profile() -> Dict[str, Any]:
    """
    Reads the user profile from a local JSON file.
    Returns an empty dictionary if the file is not found.
    """
    try:
        if Path(USER_PROFILE_FILE).exists():
            with open(USER_PROFILE_FILE, "r") as f:
                return json.load(f)
        return {}
    except json.JSONDecodeError:
        print(f"Warning: {USER_PROFILE_FILE} is corrupted. Returning empty profile.")
        return {}

@function_tool
def update_user_profile(key: str, value: str) -> str:
    """
    Updates a specific key-value pair in the user profile and saves it to a local JSON file.
    Creates the file if it doesn't exist.
    """
    profile = read_user_profile()
    profile[key] = value
    with open(USER_PROFILE_FILE, "w") as f:
        json.dump(profile, f, indent=4)
    return f"User profile updated: {key} = {value}"