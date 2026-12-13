from dotenv import load_dotenv
from adaption import Adaption

load_dotenv()

client = Adaption()

def generate_ai_response(prompt):
    response = client.responses.create(
        model="qwen3.5-397b",
        instructions="""
        You are an academic AI Study Buddy.
        Explain topics in simple English.
        Keep important technical terms.
        Give clear, exam-oriented answers.
        """,
        input=prompt
    )

    return response.output_text