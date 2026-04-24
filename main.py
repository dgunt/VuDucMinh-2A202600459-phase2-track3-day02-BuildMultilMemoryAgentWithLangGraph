import os
from dotenv import load_dotenv
from openai import OpenAI


load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")
model = os.getenv("OPENAI_MODEL", "gpt-4o-mini")

if not api_key:
    raise ValueError("Missing OPENAI_API_KEY in .env file")

client = OpenAI(api_key=api_key)


def run_agent(user_input: str) -> str:

    response = client.chat.completions.create(
        model=model,
        messages=[
            {
                "role": "system",
                "content": "You are a helpful AI assistant. Answer clearly and concisely."
            },
            {
                "role": "user",
                "content": user_input
            }
        ],
        temperature=0.2,
    )

    return response.choices[0].message.content


def main():
    print("Lab 17 Skeleton Agent")
    print("Type 'exit' to quit.\n")

    while True:
        user_input = input("User: ").strip()

        if user_input.lower() in ["exit", "quit"]:
            print("Bye.")
            break

        answer = run_agent(user_input)
        print(f"Agent: {answer}\n")


if __name__ == "__main__":
    main()