import google.generativeai as genai
from dotenv import load_dotenv
import os

load_dotenv()

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

FLASH_MODEL = "gemini-2.5-flash"
PRO_MODEL = "gemini-2.5-pro"

FLASH_INPUT_COST = 0.15
FLASH_OUTPUT_COST = 0.60

PRO_INPUT_COST = 1.25
PRO_OUTPUT_COST = 10.00

model_flash = genai.get_model(f"models/{FLASH_MODEL}")
flash_model_limits = {
    "input_tokens": model_flash.input_token_limit,
    "output_tokens": model_flash.output_token_limit,
}

model_pro = genai.get_model(f"models/{PRO_MODEL}")
pro_model_limits = {
    "input_tokens": model_pro.input_token_limit,
    "output_tokens": model_pro.output_token_limit,
}


print(f"The flash model limits are: {flash_model_limits}")
print(f"The pro model limits are: {pro_model_limits}")


llm_flash = genai.GenerativeModel(f"models/{FLASH_MODEL}")
token_count = llm_flash.count_tokens("What are shopping pants?")
print(f"The token count is: {token_count}")

response = llm_flash.generate_content("What are shopping pants?")
prompt_tokens = response.usage_metadata.prompt_token_count
response_tokens = response.usage_metadata.candidates_token_count

total_cost = (
    prompt_tokens * FLASH_INPUT_COST / 1_000_000
    + (response_tokens * FLASH_OUTPUT_COST) / 1_000_000
)

print("Total Cost U$ Flash: ", total_cost)

total_cost = (prompt_tokens * PRO_INPUT_COST) / 1_000_000 + (
    response_tokens * PRO_OUTPUT_COST
) / 100_000
print("Total Cost U$ Pro: ", total_cost)
