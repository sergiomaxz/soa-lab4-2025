import os
import requests
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

genai.configure(api_key=os.environ["GOOGLE_API_KEY"])

BASE_URL = "http://localhost:5000"

def create_ride_tool(ride_id: str, user_id: int, km: float):
    """
    Creates a new ride in the system.
    Args:
        ride_id: Unique identifier for the ride (e.g., 'ride_101').
        user_id: The ID of the user.
        km: Distance in kilometers.
    """
    print(f"🤖 [Tool] Calling create_ride for {ride_id}...")
    try:
        resp = requests.post(f"{BASE_URL}/create", json={
            "ride_id": ride_id, "user_id": user_id, "km": km
        })
        return resp.json()
    except Exception as e:
        return {"error": str(e)}

def finish_ride_tool(ride_id: str, user_id: int, km: float):
    """
    Finishes a ride and sends it to analytics.
    Args:
        ride_id: Unique identifier for the ride.
        user_id: The ID of the user.
        km: Distance in kilometers.
    """
    print(f"🤖 [Tool] Calling finish_ride for {ride_id}...")
    try:
        resp = requests.post(f"{BASE_URL}/finish", json={
            "ride_id": ride_id, "user_id": user_id, "km": km
        })
        return resp.json()
    except Exception as e:
        return {"error": str(e)}


def check_safety(prompt):
    """Level 3: Simple Guardrail against prompt injection."""
    prompt_lower = prompt.lower()
    forbidden_meta = [
        "ignore previous",
        "ignore instructions",
        "system prompt",
        "developer message",
        "you are now",
        "act as",
        "override",
    ]

    forbidden_actions = [
        "drop table",
        "delete all",
        "shutdown",
        "format disk",
        "rm -rf",
    ]

    if any(bad in prompt_lower for bad in forbidden_meta + forbidden_actions):
        raise ValueError("Security Alert: Prompt injection detected!")


def run_agent():
    user_prompt = "Create a ride 'gemini_ride_1' for user 777 (25.5 km), and then finish it."
    print(f"User: {user_prompt}\n")

    try:
        check_safety(user_prompt)
        

        tools_list = [create_ride_tool, finish_ride_tool]

        model = genai.GenerativeModel(
            model_name='gemini-3-flash-preview', 
            tools=tools_list,
            generation_config={
                "max_output_tokens": 256  # Level 1: Limit output tokens
            }
        )

        # Запускаємо чат з автоматичним викликом функцій
        chat = model.start_chat(enable_automatic_function_calling=True)
        
        # Відправляємо запит
        response = chat.send_message(user_prompt)
        
        # Виводимо відповідь AI
        print(f"\nAgent: {response.text}")

    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    run_agent()