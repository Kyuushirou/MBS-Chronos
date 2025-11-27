import json
import os

def get_user_credentials(user_key):
    config_path = os.path.join("config", "users.json")
    with open(config_path, "r") as f:
        users = json.load(f)
    
    if user_key not in users:
        raise KeyError(f"User '{user_key}' not found in users.json")
    
    return users[user_key]["email"], users[user_key]["password"]
