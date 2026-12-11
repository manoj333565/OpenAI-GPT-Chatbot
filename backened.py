
from openai import OpenAI
from dotenv import load_dotenv
import os

# =============================
# Load environment variables
# =============================

load_dotenv()

# =============================
# Read OpenAI API key
# =============================

api_key = os.getenv("OPENAI_API_KEY")

if not api_key:
    raise ValueError("OPENAI_API_KEY not found in .env file")

# =============================
# Create OpenAI client
# =============================

client = OpenAI(api_key=api_key)

# =============================
# Function to call GPT model
# =============================

def ask_gpt(model, prompt):

    response = client.responses.create(
        model=model,
        input=prompt
    )

    return response.output_text
""