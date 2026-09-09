import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

GOOGLE_API_KEY = os.getenv("GEMINI_API_KEY")
genai.configure(api_key=GOOGLE_API_KEY)
SELECTED_MODEL = "gemini-2.5-flash"

system_prompt = "List only the product names, and offer a brief description."
model_config = {
    "temperature": 0.1,
    "top_p": 1.0,
    "top_k": 64,
    "max_output_tokens": 8192,
    "response_mime_type": "text/plain",
}

llm = genai.GenerativeModel(
    model_name=SELECTED_MODEL,
    system_instruction=system_prompt,
    generation_config=model_config,
)

question = "List three sustainable fashion products to wear to the mall"
response = llm.generate_content(question)

print(f"The generated response for the question is: {response.text}")
