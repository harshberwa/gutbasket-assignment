
from dotenv import load_dotenv
from google import genai

# Load API key from .env
load_dotenv()

# Create Gemini client
client = genai.Client()

# Send a small test request
response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents="Reply with exactly: Brew Buddy connection successful!"
)

print("Gemini response:")
print(response.text)

print("\nToken usage:")
print("Input tokens:", response.usage_metadata.prompt_token_count)
print("Output tokens:", response.usage_metadata.candidates_token_count)

client.close()
