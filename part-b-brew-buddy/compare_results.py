
import json

INPUT_PRICE = 0.30
OUTPUT_PRICE = 2.50


def load_results(filename):
    with open(filename, encoding="utf-8") as file:
        return json.load(file)


def calculate_cost(results):
    avg_input = sum(
        item["input_tokens"] for item in results
    ) / len(results)

    avg_output = sum(
        item["output_tokens"] for item in results
    ) / len(results)

    input_cost = avg_input * 1000 * INPUT_PRICE / 1_000_000
    output_cost = avg_output * 1000 * OUTPUT_PRICE / 1_000_000

    return {
        "avg_input": avg_input,
        "avg_output": avg_output,
        "input_cost": input_cost,
        "output_cost": output_cost,
        "total_cost": input_cost + output_cost
    }


baseline = calculate_cost(load_results("results_baseline.json"))
optimized = calculate_cost(load_results("results_optimized.json"))

print("COST ESTIMATE PER 1,000 QUESTIONS (USD)")
print("-" * 50)

for name, data in [
    ("Baseline", baseline),
    ("Optimized", optimized)
]:
    print(f"\n{name}")
    print("Average input tokens:", round(data["avg_input"], 2))
    print("Average output tokens:", round(data["avg_output"], 2))
    print("Input cost: $", round(data["input_cost"], 6))
    print("Output cost: $", round(data["output_cost"], 6))
    print("Total cost: $", round(data["total_cost"], 6))

saving = (
    (baseline["total_cost"] - optimized["total_cost"])
    / baseline["total_cost"]
) * 100

print("\nEstimated cost reduction:", round(saving, 2), "%")
print("Actual free-tier API cost: $0, while within free-tier limits.")
