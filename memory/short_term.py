from typing import List, Dict


class ShortTermMemory:
    """
    Short-term memory:
    Lưu vài turn hội thoại gần nhất.
    Dùng như conversation buffer.
    """

    def __init__(self, max_messages: int = 6):
        self.max_messages = max_messages
        self.messages: List[Dict[str, str]] = []

    def add(self, role: str, content: str) -> None:
        self.messages.append({
            "role": role,
            "content": content
        })

        if len(self.messages) > self.max_messages:
            self.messages = self.messages[-self.max_messages:]

    def get(self) -> List[Dict[str, str]]:
        return self.messages

    def clear(self) -> None:
        self.messages = []