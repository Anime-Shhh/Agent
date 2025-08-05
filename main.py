import sys
import os
from dotenv import load_dotenv
from google import genai


def main():
    if len(sys.argv) < 3:
        print("Usage: uv run main.py <arg1> <arg2> <arg3>")
        sys.exit(1)

    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    client = genai.Client(api_key=api_key)

    # take user prompt
    prompt = input("Enter your prompt here:")
    response = client.models.generate_content(
        model="gemini-2.0-flash-001", contents=prompt
    )

    print(response.text)
    print("prompt tokens:", response.usage_metadata.prompt_token_count)
    print("response tokens:", response.usage_metadata.candidates_token_count)
    print("Hello from agent!")


if __name__ == "__main__":
    main()
