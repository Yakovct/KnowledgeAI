import os

from groq import Groq
from dotenv import load_dotenv

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

MODEL = os.getenv(
    "GROQ_MODEL",
    "llama-3.3-70b-versatile",
)


def generate_chat_response(
    messages,
    temperature=0.2,
):
    response = client.chat.completions.create(
        model=MODEL,
        messages=messages,
        temperature=temperature,
    )

    return response.choices[0].message.content


def generate_greeting(
    messages,
):
    return generate_chat_response(
        messages,
        temperature=0.3,
    )