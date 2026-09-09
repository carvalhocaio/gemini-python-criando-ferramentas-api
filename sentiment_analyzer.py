import os
import google.generativeai as genai
from google.api_core.exceptions import NotFound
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


def save_file(file_name, content):
    try:
        with open(file_name, "w", encoding="utf-8") as file:
            file.write(content)
    except IOError as e:
        print(f"Error saving file: {e}")


def analyze_sentiment(product_name, model="gemini-2.5-flash"):
    system_prompt = """
        You are a sentiment analyzer for product reviews.
        Write a paragraph with up to 50 words summarizing the reviews and
        then assign the overall sentiment for the product.
        Also identify 3 strengths and 3 weaknesses identified from the reviews.

        # Output Format

        Product Name:
        Review Summary:
        Overall Sentiment: [use only Positive, Negative or Neutral here]
        Strengths: list with three bullets
        Weaknesses: list with three bullets
    """

    user_prompt = load_file(f"data/reviews-{product_name}.txt")

    print(f"Starting sentiment analysis for product: {product_name}")
    try:
        llm = genai.GenerativeModel(
            model_name=model, system_instruction=system_prompt
        )

        response = llm.generate_content(user_prompt)
        response_text = response.text

        save_file(f"data/response-{product_name}", response_text)
    except NotFound as e:
        model = "gemini-2.5-flash"
        print(f"Error in model name: {e}")
        analyze_sentiment(product_name, model)


def main():
    product_list = [
        "Organic cotton t-shirts",
        "Recycled jeans",
        "Mineral makeup",
    ]

    for a_product in product_list:
        analyze_sentiment(a_product)


if __name__ == "__main__":
    main()
