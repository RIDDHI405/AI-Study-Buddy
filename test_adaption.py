from dotenv import load_dotenv
from adaption import Adaption

load_dotenv()

client = Adaption()

print("Connecting to Adaption...")

try:
    response = client.responses.create(
        model="qwen3.5-397b",
        instructions="You are a helpful academic tutor. Explain concepts in simple language.",
        input="Explain Artificial Intelligence with one simple example."
    )

    print("\nAI RESPONSE:")
    print(response.output_text)

except Exception as e:
    print("\nError:", e)