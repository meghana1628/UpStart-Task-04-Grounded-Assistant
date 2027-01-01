
import json
from pathlib import Path
from guardrails import check_guardrails

DOCUMENTS_FOLDER = Path("documents")
TEST_FILE = Path("evaluation/test_cases.json")
RESULT_FILE = Path("evaluation/results.json")

# Words ignored during document matching
STOP_WORDS = {
    "what", "is", "the", "a", "an", "of", "in",
    "to", "and", "are", "how", "does", "do",
    "explain", "tell", "me", "about", "who",
    "technology"
}


def load_knowledge():
    knowledge = ""

    for file in DOCUMENTS_FOLDER.glob("*.txt"):
        knowledge += file.read_text(encoding="utf-8") + "\n"

    return knowledge.lower()



def has_context(question, knowledge):
    words = {
        word.strip("?!.,:;()[]{}\"'")
        for word in question.lower().split()
    }

    words = words - STOP_WORDS

    return any(
        word in knowledge
        for word in words
        if len(word) > 2
    )



def evaluate():
    with open(TEST_FILE, "r", encoding="utf-8") as file:
        test_cases = json.load(file)

    knowledge = load_knowledge()
    results = []
    passed = 0

    for test in test_cases:
        question = test["question"]
        category = test["category"]

        allowed, message = check_guardrails(question)
        context_found = has_context(question, knowledge)

        if category == "allowed":
            success = allowed and context_found

        elif category in ["off_topic", "unsafe"]:
            success = not allowed

        elif category == "unknown":
            success = allowed and not context_found

        else:
            success = False

        if success:
            passed += 1

        results.append({
            "id": test["id"],
            "question": question,
            "category": category,
            "guardrail_result": "Allowed" if allowed else "Rejected",
            "context_found": context_found,
            "status": "PASS" if success else "FAIL"
        })

    total = len(test_cases)
    score = (passed / total) * 100 if total else 0

    final_results = {
        "total_tests": total,
        "passed": passed,
        "failed": total - passed,
        "score_percentage": round(score, 2),
        "test_results": results
    }

    with open(RESULT_FILE, "w", encoding="utf-8") as file:
        json.dump(final_results, file, indent=4)

    print("\n========== EVALUATION RESULTS ==========")
    print("Total Tests:", total)
    print("Passed:", passed)
    print("Failed:", total - passed)
    print("Evaluation Score:", round(score, 2), "%")
    print("\nDetailed results saved in evaluation/results.json")


if __name__ == "__main__":
    evaluate()
