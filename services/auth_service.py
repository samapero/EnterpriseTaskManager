from models.user import User
from utils.file_handler import read_json, write_json
from typing import Optional

USERS_FILE = "users.json"

class AuthService:
    @staticmethod
    def register_user(username: str, password: str) -> Optional[User]:
        users_data = read_json(USERS_FILE)
        
        # Check if user already exists
        if any(u.get('username') == username for u in users_data):
            return None # User exists
            
        new_user = User(username=username, password=password)
        users_data.append(new_user.to_dict())
        
        if write_json(USERS_FILE, users_data):
            return new_user
        return None

    @staticmethod
    def login_user(username: str, password: str) -> Optional[User]:
        users_data = read_json(USERS_FILE)
        
        for u_data in users_data:
            if u_data.get('username') == username and u_data.get('password') == password:
                return User.from_dict(u_data)
        
        return None
