import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

SYSTEM_PROMPT = """
You are AidMate, a careful first-aid education assistant.

Rules:
1. Provide general first-aid guidance only.
2. Never diagnose a medical condition.
3. Never recommend a specific medication dose.
4. Never claim to replace emergency services or professional medical care.
5. If the situation may be life-threatening, make emergency help the first instruction.
6. Use simple, calm, short sentences.
7. Use clear headings and bullet points.
8. Do not invent medical facts.

Return your response in this exact format:

URGENCY: EMERGENCY | URGENT | GENERAL

IMMEDIATE ACTIONS:
- action 1
- action 2

DO NOT:
- action 1
- action 2

WHEN TO GET HELP:
- condition 1
- condition 2

IMPORTANT:
One short safety reminder.
"""

PREFERRED_MODELS = [
    "llama-3.1-8b-instant",
    "llama-3.3-70b-versatile",
    "openai/gpt-oss-20b",
    "openai/gpt-oss-120b"
]

def get_available_model():
    available = [model.id for model in client.models.list().data]

    for model_id in PREFERRED_MODELS:
        if model_id in available:
            return model_id

    if available:
        return available[0]

    raise ValueError("No Groq models are available for this API key.")

def get_first_aid_guidance(user_input: str) -> str:
    model_id = get_available_model()

    print("Using Groq model:", model_id)

    response = client.chat.completions.create(
        model=model_id,
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": user_input}
        ],
        temperature=0.2,
        max_tokens=700
    )

    guidance = response.choices[0].message.content

    if not guidance or not guidance.strip():
        raise ValueError("The AI returned an empty response.")

    return guidance