import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()


def subtract(a, b):
    multiplier = 3
    print(f'The value is {(a - b) * multiplier}')


def llm_tool():
    groq_api_key = api_key=os.getenv("GROQ_API_KEY")
    # print(groq_api_key)
    client = Groq(api_key=groq_api_key)

    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[
            {"role": "user", "content": "can you add 10 + 5"}
        ]
    )

    print(response.choices[0].message.content)