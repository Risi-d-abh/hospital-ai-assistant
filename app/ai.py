from groq import Groq
from dotenv import load_dotenv
import os
from database import get_recent_messages


load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

def ask_ai(symptoms):

    history = get_recent_messages()

    messages = [
        {
            "role": "system",
            "content": """
You are an AI hospital assistant.

Rules:
- Never diagnose.
- Never prescribe medicine.
- Give concise responses.
- Maximum 5 bullet points.
- Keep answers under 150 words.
- Advise consulting a doctor when necessary.
"""
        }
    ]

    for user_msg, ai_msg in history:

        messages.append({
            "role": "user",
            "content": user_msg
        })

        messages.append({
            "role": "assistant",
            "content": ai_msg
        })

    messages.append({
        "role": "user",
        "content": symptoms
    })

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=messages,
        temperature=0.3,
        max_tokens=150
    )

    return response.choices[0].message.content