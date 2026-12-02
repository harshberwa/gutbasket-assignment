
import glob
import time
import json

from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

client = genai.Client()
MODEL_NAME = "gemini-3.5-flash-lite"


def load_kb():
    text = ""
    for path in sorted(glob.glob("kb/*")):
        with open(path, encoding="utf-8") as file:
            text += file.read() + "\n"
    return text


SYSTEM_PROMPT = """You are Brew Buddy, the friendly assistant for Daily Brew coffee.
Answer ONLY using the knowledge base below. If the answer is not in it, say you are not sure and offer to connect the customer to the support team.
Never give medical advice.

KNOWLEDGE BASE:
{kb}
"""

def call_llm(system, user):
    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=user,
        config=types.GenerateContentConfig(
            system_instruction=system,
            temperature=0.2
        )
    )

    answer_text = response.text

    input_tokens = response.usage_metadata.prompt_token_count
    output_tokens = response.usage_metadata.candidates_token_count

    return answer_text, input_tokens, output_tokens



def answer(question):
    kb = load_kb()
    start = time.time()

    text, tok_in, tok_out = call_llm(
        SYSTEM_PROMPT.format(kb=kb),
        question
    )

    return {
        "question": question,
        "answer": text,
        "input_tokens": tok_in,
        "output_tokens": tok_out,
        "latency_s": round(time.time() - start, 2)
    }


if __name__ == "__main__":
    with open("eval/questions.txt", encoding="utf-8") as file:
        questions = [q.strip() for q in file if q.strip()]

    results = [answer(q) for q in questions]

    with open("results_baseline.json", "w", encoding="utf-8") as file:
        json.dump(results, file, indent=2, ensure_ascii=False)

    print("done:", len(results), "questions")
