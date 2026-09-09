import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

GOOGLE_API_KEY = os.getenv("GEMINI_API_KEY")
genai.configure(api_key=GOOGLE_API_KEY)
SELECTED_MODEL = "gemini-2.5-flash"


def categorize_product(product_name, possible_categories_list):
    system_prompt = f"""
        You are a product categorizer.
        You must use only the categories present in the list below.

        # List of Valid Categories
        {possible_categories_list.split(",")}

        # Output Format
        Product: Product Name
        Category: present the product's category

        # Output Example
        Product: Electric toothbrush with solar charging
        Category: Green Electronics
    """

    llm = genai.GenerativeModel(
        model_name=SELECTED_MODEL, system_instruction=system_prompt
    )

    response = llm.generate_content(product_name)
    return response.text


def main():
    possible_categories_list = "Green Electronics,Sustainable Fashion,Eco-Friendly Cleaning Products,Organic Food,Sustainable Personal Care Products"

    product = input("Enter the product you want to classify: ")

    while product != "":
        print(f"Response: {categorize_product(product, possible_categories_list)}")
        product = input("Enter the product you want to classify: ")


if __name__ == "__main__":
    main()
