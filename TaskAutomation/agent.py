import json
import os
from groq import Groq
from dotenv import load_dotenv


def decide_task(user_input):
    prompt = f"""
       You are an AI assistant.
        Extract:
        1. Task (summarize / calculate / uppercase)
        2. Clean input for the task
    
        Respond ONLY in JSON format like:
        {{
          "task": "calculate",
          "input": "10 + 5"
        }}

        User input: {user_input}
       """
    groq_api_key = api_key = os.getenv("GROQ_API_KEY")
    client = Groq(api_key=groq_api_key)

    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    print(response)
    content = response.choices[0].message.content.strip().lower()

    try:
        return json.loads(content)
    except:
        return {"task": "unknown", "input": user_input}
