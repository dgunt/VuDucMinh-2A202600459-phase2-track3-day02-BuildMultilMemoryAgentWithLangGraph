from memory.short_term import ShortTermMemory
from memory.long_term import LongTermMemory
from memory.episodic import EpisodicMemory
from memory.semantic import SemanticMemory


def test_short_term():
    memory = ShortTermMemory(max_messages=3)

    memory.add("user", "Xin chào")
    memory.add("assistant", "Chào bạn")
    memory.add("user", "Tôi tên Minh")
    memory.add("assistant", "Rất vui được gặp Minh")

    print("SHORT-TERM:")
    print(memory.get())
    print()


def test_long_term():
    memory = LongTermMemory()

    memory.update("name", "Minh")
    memory.update("allergy", "sữa bò")
    memory.update("allergy", "đậu nành")

    print("LONG-TERM:")
    print(memory.get())
    print("Expected allergy = đậu nành")
    print()


def test_episodic():
    memory = EpisodicMemory()

    memory.save(
        event="completed_lab_step",
        detail="User completed skeleton agent",
        outcome="Agent can call OpenAI API successfully"
    )

    print("EPISODIC:")
    print(memory.get_recent())
    print()


def test_semantic():
    memory = SemanticMemory()

    memory.add(
        title="LangGraph",
        content="LangGraph is a framework for building stateful multi-step agents."
    )

    memory.add(
        title="Memory System",
        content="Agents can use short-term, long-term, episodic, and semantic memory."
    )

    print("SEMANTIC:")
    print(memory.search("What is LangGraph?"))
    print()


if __name__ == "__main__":
    test_short_term()
    test_long_term()
    test_episodic()
    test_semantic()