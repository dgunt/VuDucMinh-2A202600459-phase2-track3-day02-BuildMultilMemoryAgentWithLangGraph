from typing import List, Dict, Any
from datetime import datetime


class EpisodicMemory:
    """
    Episodic memory:
    Lưu sự kiện/trải nghiệm đã xảy ra trong quá trình tương tác.
    Ví dụ:
    - user vừa hoàn thành bài lab nào
    - agent đã giúp debug lỗi gì
    - outcome của một task
    """
    def __init__(self):
        self.episodes: List[Dict[str, Any]] = []

    def save(self, event: str, detail: str, outcome: str = "") -> None:
        self.episodes.append({
            "timestamp": datetime.now().isoformat(timespec="seconds"),
            "event": event,
            "detail": detail,
            "outcome": outcome
        })

    def get_recent(self, limit: int = 3) -> List[Dict[str, Any]]:
        return self.episodes[-limit:]

    def clear(self) -> None:
        self.episodes = []