import os

def get_api_key() -> str:
    # Option 1: Read from environment variable
    key = os.getenv("OPENAI_API_KEY")
    if key:
        return key

    # Option 2: Hardcode here for testing (NOT recommended for production)
    return "sk-your-api-key-here"
