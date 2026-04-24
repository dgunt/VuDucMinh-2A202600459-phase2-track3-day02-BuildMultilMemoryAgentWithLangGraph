from typing import List


class MemoryRouter:
    """
    Rule-based memory router.

    Mục tiêu:
    - query về thông tin cá nhân -> long_term
    - query về việc/lần trước/hôm qua -> episodic
    - query hỏi kiến thức -> semantic
    - query nối tiếp hội thoại -> short_term
    """

    def route(self, query: str) -> List[str]:
        q = query.lower()

        routes = []

        # Long-term profile memory
        profile_keywords = [
            "tôi tên",
            "mình tên",
            "tôi thích",
            "mình thích",
            "tôi dị ứng",
            "mình dị ứng",
            "mục tiêu của tôi",
            "goal của tôi",
            "mục tiêu nghề nghiệp",
            "trở thành",
        ]

        if any(keyword in q for keyword in profile_keywords):
            routes.append("long_term")

        # Episodic memory
        episodic_keywords = [
            "hôm qua",
            "lần trước",
            "trước đó",
            "đã làm gì",
            "đã học gì",
            "bài lab trước",
            "task trước"
        ]

        if any(keyword in q for keyword in episodic_keywords):
            routes.append("episodic")

        # Semantic memory
        semantic_keywords = [
            "là gì",
            "giải thích",
            "khái niệm",
            "memory system",
            "langgraph",
            "semantic",
            "agent"
        ]

        if any(keyword in q for keyword in semantic_keywords):
            routes.append("semantic")

        # Short-term memory
        short_term_keywords = [
            "vừa nói",
            "ở trên",
            "như mình nói",
            "câu trước",
            "ý đó",
            "mình vừa nói",
            "tôi vừa nói"
        ]

        if any(keyword in q for keyword in short_term_keywords):
            routes.append("short_term")

        # Default route
        if not routes:
            routes = ["short_term", "semantic"]

        return routes