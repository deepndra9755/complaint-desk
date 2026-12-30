
import os
from dotenv import load_dotenv
from openai import AsyncOpenAI
from desk import model


SYSTEM = """You are a banking complaint classification specialist.

Classify the customer's complaint.

Return ONLY valid JSON with exactly these fields:
{
    "category": "Card",
    "urgency": "high",
    "reason": "Reason within 200 characters."
}

Allowed categories: Card, Loan, Account, Digital.
Allowed urgency: high, medium, low.
Reason must not exceed 200 characters.

Return JSON only. No Markdown or additional text.
"""

load_dotenv(override=True)

async def client_creation():
    client = AsyncOpenAI(api_key=os.getenv("API_KEY"),base_url=os.getenv("BASE_URL"))
    return client


async def start_chat(loaded_class: model.Csv_Loaded,client: AsyncOpenAI):
    model_input = [
        {"role": "system", "content": SYSTEM},
        {"role": "user", "content": loaded_class.text}
    ]

    response = await client.chat.completions.create(messages=model_input,model=os.getenv("MODEL"), response_format={"type": "json_object"})
    
    print("prompt token ",response.usage.prompt_tokens)
    print("completion_tokens ",response.usage.completion_tokens)
    print("total_tokens ",response.usage.total_tokens)
    return response.choices[0].message.content
