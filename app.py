import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv(dotenv_path=".env")

print("KEY:", os.getenv("OPENAI_API_KEY"))  # debug

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=os.getenv("OPENAI_API_KEY"),
    default_headers={
        "HTTP-Referer": "http://localhost",
        "X-Title": "AI Chatbot Project"
    }
)

with open("data.txt", "r") as f:
    business_data = f.read()

def ask_bot(question):
    prompt = f"""
    You are a helpful restaurant assistant.
    Use this information:
    {business_data}

    Answer this question:
    {question}
    """

    response = client.chat.completions.create(
        model="openai/gpt-3.5-turbo",
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    return response.choices[0].message.content


while True:
    user_input = input("You: ")

    if user_input.lower() == "exit":
        break

    try:
        answer = ask_bot(user_input)
        print("Bot:", answer)
    except Exception as e:
        print("Error:", e)