import uuid
import json
from dataclasses import dataclass, field
from datetime import datetime, timezone


@dataclass
class MessageV1:
    sender: str
    recipient: str
    method: str
    payload: dict = field(default_factory=dict)
    correlation_id: str = field(default_factory=lambda: str(uuid.uuid4()))
    timestamp: str = field(default_factory=lambda: datetime.now(timezone.utc).isoformat())
    version: str = "1.0"

    def to_json(self):
        return json.dumps(self.__dict__)

    @classmethod
    def from_json(cls, json_str):
        return cls(**json.loads(json_str))
