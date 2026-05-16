import json
import os
from pathlib import Path

# Base directory for data
BASE_DIR = Path(__file__).resolve().parent.parent / "data"

def ensure_data_dir():
    if not BASE_DIR.exists():
        BASE_DIR.mkdir(parents=True)

def read_json(filename: str) -> list:
    ensure_data_dir()
    filepath = BASE_DIR / filename
    if not filepath.exists():
        with open(filepath, 'w') as f:
            json.dump([], f)
        return []
    
    try:
        with open(filepath, 'r') as f:
            return json.load(f)
    except json.JSONDecodeError:
        return []

def write_json(filename: str, data: list) -> bool:
    ensure_data_dir()
    filepath = BASE_DIR / filename
    try:
        with open(filepath, 'w') as f:
            json.dump(data, f, indent=4)
        return True
    except Exception as e:
        print(f"Error writing to {filename}: {e}")
        return False
