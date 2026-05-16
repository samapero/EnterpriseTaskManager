from dataclasses import dataclass, asdict, field
from datetime import datetime
import uuid
from typing import List, Optional

@dataclass
class Task:
    user_id: str
    title: str
    description: str = ""
    priority: str = "Medium" # High, Medium, Low
    status: str = "Pending" # Pending, In Progress, Completed
    category: str = "General"
    tags: List[str] = field(default_factory=list)
    due_date: Optional[str] = None
    is_recurring: bool = False
    task_id: str = None
    created_at: str = None

    def __post_init__(self):
        if self.task_id is None:
            self.task_id = str(uuid.uuid4())
        if self.created_at is None:
            self.created_at = datetime.now().isoformat()

    def to_dict(self):
        return asdict(self)

    @classmethod
    def from_dict(cls, data):
        return cls(**data)
