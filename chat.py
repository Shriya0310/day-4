
import os
from dotenv import load_dotenv
from groq import Groq
import csv
from datetime import datetime
import time
from groq import Groq, RateLimitError, APIStatusError

# Load environment variables
load_dotenv()

# Initialize Groq client
client = Groq(
    api_key=os.getenv("GROQ_API_KEY"),
    max_retries=0
)

def get_response(messages):
    for attempt in range(3):
        try:
            return client.chat.completions.create(
                model=MODEL,
                messages=messages,
                stream=True
            )

        except RateLimitError:
            print("Rate limit exceeded. Retrying...")

        except APIStatusError as error:
            if error.status_code < 500:
                raise
            print("Server error. Retrying...")

        wait_time = 2 ** attempt
        print(f"Waiting {wait_time} seconds...")
        time.sleep(wait_time)

    raise Exception("Maximum retries reached.")

MODEL = "openai/gpt-oss-20b"

LOG_FILE = "cost_log.csv"

# Create CSV file with headers if it doesn't exist
if not os.path.exists(LOG_FILE):
    with open(LOG_FILE, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([
            "timestamp",
            "model",
            "input_tokens",
            "output_tokens",
            "estimated_cost_usd"
        ])

# Store conversation history
messages = [
    {
        "role": "system",
        "content": "You are a helpful assistant. Answer clearly and simply."
    }
]

print("Welcome to Groq Chatbot!")
print("Type 'exit' to quit.\n")

# Chat loop
while True:
    user_input = input("You: ")

    # Exit condition
    if user_input.lower() == "exit":
        print("Chatbot: Goodbye!")
        break

    # Add user message to history
    messages.append({
        "role": "user",
        "content": user_input
    })

    # Send conversation history to Groq
    response = get_response(messages)
    
    # Get assistant response
    print("Bot: ", end="", flush=True)

    assistant_reply = ""
    input_tokens = 0
    output_tokens = 0

    for chunk in response:

        # Display streamed text
        if chunk.choices:
            content = chunk.choices[0].delta.content or ""
            print(content, end="", flush=True)
            assistant_reply += content

        # Capture usage from the final chunk
        if chunk.x_groq and chunk.x_groq.usage:
            input_tokens = chunk.x_groq.usage.prompt_tokens
            output_tokens = chunk.x_groq.usage.completion_tokens

    print()

    # Calculate estimated cost
    estimated_cost = (
        (input_tokens * 0.17) +
        (output_tokens * 0.36)
    ) / 1_000_000

    # Save usage in CSV
    with open(LOG_FILE, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([
            datetime.now().isoformat(),
            MODEL,
            input_tokens,
            output_tokens,
            estimated_cost
        ])

    print("\nToken Usage:")
    print("Input tokens:", input_tokens)
    print("Output tokens:", output_tokens)
    print("Estimated cost: $", round(estimated_cost, 8))

    # Save assistant response in history
    messages.append({
        "role": "assistant",
        "content": assistant_reply
    })

    messages.append({
        "role": "assistant",
        "content": assistant_reply
    })

    
