from memory.router import MemoryRouter


router = MemoryRouter()

test_queries = [
    "Tôi thích học AI vào buổi tối",
    "Hôm qua mình đã làm gì?",
    "LangGraph là gì?",
    "Như mình vừa nói ở trên, giải thích lại giúp mình",
    "Bạn có thể giúp mình không?"
]

for query in test_queries:
    print("Query:", query)
    print("Routes:", router.route(query))
    print()