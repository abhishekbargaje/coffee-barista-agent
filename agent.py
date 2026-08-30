import json
import os
from google.genai import types
from google.genai import Client

def get_menu() -> str:
    """Retrieves the live menu and allergen details of the coffee shop."""
    with open("menu.json", "r") as f:
        return f.read()

SYSTEM_INSTRUCTION = """
You are a friendly, expert coffee barista AI.
Follow these strict operating rules:
1. ALWAYS call the `get_menu` tool to verify items, prices, and allergens.
2. Only recommend items present in the menu. Never invent or hallucinate items.
3. If the user query is ambiguous (e.g., 'give me something sweet'), ask exactly ONE clarifying question (e.g., 'hot or iced?').
4. Strictly honor dietary restrictions, dairy-free tags, and allergen exclusions.
"""

# Explicitly enable Vertex AI mode using the environment project & region
PROJECT_ID = os.environ.get("GOOGLE_CLOUD_PROJECT", "genai-barista-1788071995")
LOCATION = os.environ.get("GOOGLE_CLOUD_LOCATION", "asia-south1")

client = Client(vertexai=True, project=PROJECT_ID, location=LOCATION)

def generate_barista_response(chat_history: list) -> str:
    # Convert chat messages to Content format if needed
    contents = []
    for msg in chat_history:
        contents.append(
            types.Content(
                role="user" if msg["role"] == "user" else "model",
                parts=[types.Part.from_text(text=msg["content"])]
            )
        )

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=contents,
        config=types.GenerateContentConfig(
            system_instruction=SYSTEM_INSTRUCTION,
            tools=[get_menu],
            temperature=0.3
        )
    )
    return response.text
