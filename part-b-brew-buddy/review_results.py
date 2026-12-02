import json

with open("results_optimized.json", encoding="utf-8") as file:
    results = json.load(file)

print("Total questions:", len(results))

for i, result in enumerate(results, start=1):
    print(f"\nQ{i}. {result['question']}")
    print("Answer:", result["answer"])
    print("Retrieved KB:", result["retrieved_kb_ids"])
    print("-" * 70)