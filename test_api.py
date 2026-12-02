
import os
from dotenv import load_dotenv
from groq import Groq

# Load API key from .env
load_dotenv()

# Create Groq client
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

# Send a basic API request
response = client.chat.completions.create(
    model="openai/gpt-oss-20b",
    messages=[
        {
            "role": "user",
            "content": "Hello! Introduce yourself in one sentence."
        }
    ]
)

# Display the response
print("Groq Response:")
print(response.choices[0].message.content)

# Display token usage
print("\nToken Usage:")
print("Input tokens:", response.usage.prompt_tokens)
print("Output tokens:", response.usage.completion_tokens)
