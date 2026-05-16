from dataclasses import dataclass, asdict
from datetime import datetime
import uuid

@dataclass
class User:
    username: str
    password: str  # Plaintext initially, will be bcrypted in Module 10
    user_id: str = None
    created_at: str = None

    def __post_init__(self):
        if self.user_id is None:
            self.user_id = str(uuid.uuid4())
        if self.created_at is None:
            self.created_at = datetime.now().isoformat()

    def to_dict(self):
        return asdict(self)

    @classmethod
    def from_dict(cls, data):
        return cls(**data)
