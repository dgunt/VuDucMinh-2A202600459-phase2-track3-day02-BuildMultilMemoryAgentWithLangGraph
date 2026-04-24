from typing import Dict, Any, Optional


class LongTermMemory:
    """
    Long-term profile memory:
    Lưu thông tin lâu dài về user:
    - name
    - preference
    - allergy
    - goal
    """

    def __init__(self):
        self.profile: Dict[str, Any] = {}

    def update(self, key: str, value: Any) -> None:
        """
        Conflict handling cơ bản:
        Nếu key đã tồn tại thì ghi đè bằng value mới.
        """
        self.profile[key] = value

    def get(self, key: Optional[str] = None) -> Any:
        if key:
            return self.profile.get(key)
        return self.profile

    def clear(self) -> None:
        self.profile = {}