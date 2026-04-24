from dotenv import load_dotenv
import os
from openai import OpenAI

from state import create_initial_state
from memory.short_term import ShortTermMemory
from memory.long_term import LongTermMemory
from memory.episodic import EpisodicMemory
from memory.semantic import SemanticMemory
from memory.router import MemoryRouter


load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
model = os.getenv("OPENAI_MODEL", "gpt-4o-mini")


# INIT MEMORY
short_term = ShortTermMemory()
long_term = LongTermMemory()
episodic = EpisodicMemory()
semantic = SemanticMemory()

router = MemoryRouter()
state = create_initial_state()

semantic.add(
    title="LangGraph",
    content="LangGraph là framework giúp xây dựng agent có state, graph flow, node và edge."
)

semantic.add(
    title="Agent Memory System",
    content="Agent memory system gồm short-term, long-term, episodic và semantic memory."
)

semantic.add(
    title="Short-term memory",
    content="Short-term memory lưu các turn hội thoại gần nhất để agent hiểu ngữ cảnh hiện tại."
)



def retrieve_memory(query: str):
    routes = router.route(query)

    state["messages"] = short_term.get()

    if "long_term" in routes:
        state["user_profile"] = long_term.get()

    if "episodic" in routes:
        state["episodes"] = episodic.get_recent()

    if "semantic" in routes:
        state["semantic_hits"] = semantic.search(query)

    return routes



def build_prompt(query: str) -> str:
    return f"""
You are an AI assistant with memory.

User profile:
{state['user_profile']}

Past experiences:
{state['episodes']}

Relevant knowledge:
{state['semantic_hits']}

Recent conversation:
{state['messages']}

Answer the user based on the context above.

User: {query}
"""


def call_llm(prompt: str) -> str:
    response = client.chat.completions.create(
        model=model,
        messages=[
            {"role": "system", "content": "You are a helpful AI."},
            {"role": "user", "content": prompt}
        ],
        temperature=0.2
    )

    return response.choices[0].message.content


def update_memory(query: str, response: str):
    # short-term
    short_term.add("user", query)
    short_term.add("assistant", response)

    q = query.lower()

    # long-term: name
    if "tôi tên" in q or "mình tên" in q:
        name = query.split("tên")[-1].strip()
        long_term.update("name", name)

    # long-term: allergy with conflict handling
    if "dị ứng" in q:
        if "đậu nành" in q:
            long_term.update("allergy", "đậu nành")
        elif "sữa bò" in q:
            long_term.update("allergy", "sữa bò")
        else:
            value = query.split("dị ứng")[-1].strip()
            long_term.update("allergy", value)
    
    if "mục tiêu" in q and "là" in q:
        goal = query.split("là")[-1].strip()
        long_term.update("goal", goal)

    elif "trở thành" in q:
        goal = query.split("trở thành")[-1].strip()
        long_term.update("goal", goal)

    # episodic
    episodic.save(
        event="conversation",
        detail=query,
        outcome=response
    )


def run_agent(query: str) -> str:
    routes = retrieve_memory(query)
    prompt = build_prompt(query)
    response = call_llm(prompt)
    update_memory(query, response)

    print(f"[ROUTES] {routes}")

    return response

def reset_memory():
    global state

    short_term.clear()
    long_term.clear()
    episodic.clear()
    state = create_initial_state()

if __name__ == "__main__":
    print("Agent with Memory")
    print("Type 'exit' to quit.\n")

    while True:
        query = input("User: ")

        if query.lower() == "exit":
            break

        answer = run_agent(query)
        print("Agent:", answer)
        print()

