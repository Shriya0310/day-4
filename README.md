# Day 4 – Groq Streaming CLI Chatbot

## Overview
A command-line chatbot built using Python and the Groq API. It supports conversation history, streaming responses, token usage tracking, estimated API cost logging, and automatic retries for rate limits and server errors.

## Features
- Integrates with the Groq API.
- Secure API key management using environment variables and `.env`.
- Maintains conversation history.
- Streams responses in real time.
- Tracks input and output token usage.
- Estimates API costs and records them in `cost_log.csv`.
- Retries failed API requests for HTTP 429 and 5xx errors using exponential backoff.

## Technologies Used
- Python
- Groq API
- Groq Python SDK
- python-dotenv
- CSV

## Project Setup

1. Clone the repository.
2. Install dependencies:

   ```bash
   uv sync
   ```

3. Create a `.env` file in the project root:

   ```env
   GROQ_API_KEY=your_groq_api_key
   ```

4. Run the chatbot:

   ```bash
   uv run python chat.py
   ```

5. Type `exit` to close the chatbot.

## Cost Logging
The chatbot records the timestamp, model name, input tokens, output tokens, and estimated API cost in `cost_log.csv`.

## Security
The `.env` file is excluded from Git using `.gitignore`. Never commit or share your actual API key.
