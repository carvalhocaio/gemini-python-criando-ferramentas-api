import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
genai.configure(api_key=GEMINI_API_KEY)
model = "gemini-2.5-flash"


def load_file(file_name):
    try:
        with open(file_name, "r") as file:
            data = file.read()
            return data
    except IOError as e:
        print(f"Error: {e}")


system_prompt = """
Identify the purchase profile for each of the following customers.

The output format should be:

customer - describe the customer profile in 3 words
"""

user_prompt = load_file("data/purchase_profile.csv")

flash_model = genai.GenerativeModel(f"models/{model}")
token_count = flash_model.count_tokens(user_prompt)

TOKEN_LIMIT = 3000

if token_count.total_tokens >= TOKEN_LIMIT:
    model = "gemini-2.5-pro"

print(f"The selected model was: {model}")

llm = genai.GenerativeModel(model_name=model, system_instruction=system_prompt)

response = llm.generate_content(user_prompt)
print(f"Response: {response.text}")
