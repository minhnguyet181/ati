import csv, json
from templates import TEMPLATES

def preprocess(text: str) -> str:
    return text.lower().strip()

def classify_intent(q: str) -> str:
    q = preprocess(q)
    if any(k in q for k in ["price", "how much", "discount", "quotation"]):
        return "pricing"
    elif any(k in q for k in ["ship", "deliver", "transport", "days"]):
        return "shipping"
    elif any(k in q for k in ["warranty", "return", "defect", "repair"]):
        return "warranty"
    elif any(k in q for k in ["feature", "info", "ingredient", "suitable"]):
        return "product"
    return "other"

def generate_reply(intent: str, name: str) -> str:
    return TEMPLATES[intent].format(name=name)

def main():
    results = []
    with open("questions_sample.csv", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            name, question = row["name"], row["question"]
            intent = classify_intent(question)
            reply = generate_reply(intent, name)
            results.append({"name": name, "question": question,
                            "intent": intent, "reply": reply})

    # Save CSV
    with open("replies.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=results[0].keys())
        writer.writeheader()
        writer.writerows(results)

    # Save JSON
    with open("replies.json", "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2, ensure_ascii=False)

    # Print statistics
    stats = {}
    for r in results:
        stats[r["intent"]] = stats.get(r["intent"], 0) + 1
    print("Intent statistics:", stats)

if __name__ == "__main__":
    main()
