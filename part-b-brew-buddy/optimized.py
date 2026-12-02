
import re
import glob
import json
import time
import argparse

from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

client = genai.Client()
MODEL_NAME = "gemini-3.5-flash-lite"


def load_kb():
    entries = []

    for path in sorted(glob.glob("kb/*.json")):
        with open(path, encoding="utf-8") as file:
            entries.append(json.load(file))

    return entries


# Maps customer language to relevant KB categories.
INTENT_KEYWORDS = {
    "health-safety": {
        "pregnancy", "pregnant", "heart", "condition",
        "medical", "medicine", "medication", "doctor",
        "safe", "safety", "health"
    },
    "storage": {
        "store", "storage", "storing", "beans", "bean",
        "fridge", "refrigerator", "refrigerated",
        "opened", "opening", "keep", "kitne", "din",
        "chalega", "last"
    },
    "instant-coffee": {
        "instant", "powder", "dissolved"
    },
    "damaged-products": {
        "damaged", "broken", "incorrect", "missing"
    },
    "order-modification": {
        "address", "change", "modify", "modification"
    },
    "orders": {
        "order", "arrived", "delivery", "shipping",
        "shipped", "status", "late"
    },
    "offers": {
        "promotion", "promotional", "discount",
        "offer", "offers", "campaign"
    },
    "caffeine": {
        "caffeine", "mg", "amount", "content",
        "sensitive", "tolerance", "hazelnut"
    },
    "brewing": {
        "brew", "brewing", "steep", "coarse",
        "ground", "ratio", "water", "prepare", "home"
    }
}


# Maps intents to exact KB IDs.
INTENT_TO_KB_IDS = {
    "health-safety": ["kb-003"],
    "storage": ["kb-001", "kb-007"],
    "instant-coffee": ["kb-008"],
    "damaged-products": ["kb-013"],
    "order-modification": ["kb-012"],
    "orders": ["kb-004", "kb-011"],
    "offers": ["kb-014"],
    "caffeine": ["kb-005", "kb-010"],
    "brewing": ["kb-002", "kb-006", "kb-009"]
}


# More specific intents take priority over general intents.
INTENT_PRIORITY = [
    "health-safety",
    "damaged-products",
    "order-modification",
    "instant-coffee",
    "storage",
    "offers",
    "caffeine",
    "orders",
    "brewing"
]


def retrieve_kb(question, kb, top_k=3):
    question_words = set(
        re.findall(r"[a-zA-Z]+", question.lower())
    )

    matched_intent = None

    # Select the highest-priority matching intent.
    for intent in INTENT_PRIORITY:
        keywords = INTENT_KEYWORDS[intent]

        if question_words.intersection(keywords):
            matched_intent = intent
            break

    if matched_intent is None:
        return []

    # Select specific KB entries based on the question.
    if matched_intent == "storage":
        if question_words.intersection({"bean", "beans"}):
            selected_ids = ["kb-007", "kb-001"]
        else:
            selected_ids = ["kb-001"]

    elif matched_intent == "caffeine":
        if question_words.intersection({"sensitive", "tolerance"}):
            selected_ids = ["kb-010", "kb-005"]
        else:
            selected_ids = ["kb-005"]

    else:
        selected_ids = INTENT_TO_KB_IDS[matched_intent]

    kb_by_id = {
        entry["id"]: entry
        for entry in kb
    }

    return [
        kb_by_id[kb_id]
        for kb_id in selected_ids
        if kb_id in kb_by_id
    ][:top_k]



SYSTEM_PROMPT = """You are Brew Buddy, the friendly assistant for Daily Brew coffee.

Rules:
1. Answer the customer's complete question using all relevant details explicitly available in the knowledge base. For opened Daily Brew cold brew, always mention BOTH storage at 2–6°C and finishing it within 7 days. Never omit either condition.
2. For questions asking whether milk can replace water in instant coffee, explain that the provided information only confirms adding hot water first and adding milk or sugar according to preference. Do not claim that milk can directly replace water.
3. If no relevant knowledge base entry is provided, politely explain that the question is outside Daily Brew's available information. Do not guess or redirect unrelated questions to customer support.
4. If the question is about a Daily Brew product but the requested detail is missing from the knowledge base, clearly say that the information is not available. Never invent an answer.
5. For complaints or angry customers, first acknowledge their frustration with a brief empathetic sentence before providing relevant information or next steps.
6. Never provide medical advice. For pregnancy, heart conditions or medication questions, advise customers to consult their doctor.
7. Be polite, concise and helpful.
8. Respond in the same language as the customer's question. Use Hinglish only when the customer asks in Hinglish. Do not switch languages unnecessarily.
9. Never claim that you can transfer, connect, or hand over the customer to support. No support integration is available. When support is genuinely needed, ask the customer to contact the support team directly.
10. For address changes or order modifications, never say or imply that a change is possible or confirmed. Ask the customer to contact support with their order number. Explain that changes cannot be guaranteed after an order has shipped.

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

    relevant_entries = retrieve_kb(question, kb)

    if relevant_entries:
        kb_text = "\n".join(
            entry["text"] for entry in relevant_entries
        )
    else:
        kb_text = "No relevant knowledge base entry was found."

    text, tok_in, tok_out = call_llm(
        SYSTEM_PROMPT.format(kb=kb_text),
        question
    )

    return {
        "question": question,
        "answer": text,
        "input_tokens": tok_in,
        "output_tokens": tok_out,
        "retrieved_kb_ids": [
            entry["id"] for entry in relevant_entries
        ],
        "latency_s": round(time.time() - start, 2)
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--support-tests",
        action="store_true",
        help="Run only targeted support tests"
    )
    args = parser.parse_args()

    if args.support_tests:
        support_questions = [
    "Your delivery service is terrible! My coffee still hasn't arrived. Fix this immediately!"
]

        print("--- Support Wording Tests ---")

        for question in support_questions:
            result = answer(question)

            print("\nQuestion:", result["question"])
            print("Answer:", result["answer"])
            print("Retrieved KB IDs:", result["retrieved_kb_ids"])

    else:
        with open("eval/questions.txt", encoding="utf-8") as file:
            test_questions = [
                q.strip() for q in file if q.strip()
            ]

        print("Total questions:", len(test_questions))

        results = []

        for index, question in enumerate(test_questions, start=1):
            print(f"\nProcessing Q{index}: {question}")

            result = answer(question)
            results.append(result)

            print("Answer:", result["answer"])
            print("Retrieved KB IDs:", result["retrieved_kb_ids"])
            print("Input tokens:", result["input_tokens"])
            print("Output tokens:", result["output_tokens"])
            print("Latency:", result["latency_s"], "seconds")

        with open("results_optimized.json", "w", encoding="utf-8") as file:
            json.dump(results, file, indent=2, ensure_ascii=False)

        print(
            "\nOptimized evaluation completed:",
            len(results),
            "questions"
        )

    client.close()