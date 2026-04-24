from typing import List, Dict


class SemanticMemory:
    """
    Semantic memory:
    Lưu kiến thức và retrieve theo query.
    Bản MVP dùng keyword search fallback.
    Sau này có thể thay bằng Chroma/FAISS.
    """

    def __init__(self):
        self.documents: List[Dict[str, str]] = []

    def add(self, title: str, content: str) -> None:
        self.documents.append({
            "title": title,
            "content": content
        })

    def search(self, query: str, limit: int = 3) -> List[Dict[str, str]]:
        query_lower = query.lower()
        results = []

        for doc in self.documents:
            text = f"{doc['title']} {doc['content']}".lower()

            if any(word in text for word in query_lower.split()):
                results.append(doc)

        return results[:limit]

    def clear(self) -> None:
        self.documents = []