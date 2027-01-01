
import os
from pathlib import Path
from dotenv import load_dotenv
from google import genai
from guardrails import check_guardrails

# Load API key
load_dotenv()
API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise ValueError("Gemini API key not found in .env file")

client = genai.Client(api_key=API_KEY)

MODEL = "gemini-3.5-flash-lite"
DOCUMENTS_FOLDER = Path("documents")


# Load knowledge documents
def load_documents():
    knowledge = ""

    for file_path in DOCUMENTS_FOLDER.glob("*.txt"):
        content = file_path.read_text(encoding="utf-8")
        knowledge += f"\nSource: {file_path.name}\n{content}\n"

    return knowledge


# Retrieve relevant context
def retrieve_context(question, knowledge):
    question_words = set(question.lower().split())

    relevant_sections = []

    for section in knowledge.split("Source:"):
        if not section.strip():
            continue

        section_words = set(section.lower().split())
        common_words = question_words.intersection(section_words)

        if common_words:
            relevant_sections.append(section)

    return "\n".join(relevant_sections)


# Main assistant function
def ask_assistant(question):

    # Step 1: Guardrails
    allowed, message = check_guardrails(question)

    if not allowed:
        print("\nAssistant:", message)
        return

    # Step 2: Load knowledge
    knowledge = load_documents()

    # Step 3: Retrieve context
    context = retrieve_context(question, knowledge)

    if not context.strip():
        print("\nAssistant: The answer is not available in my knowledge documents.")
        return

    # Step 4: Generate grounded answer
    prompt = f"""
You are a Grounded AI Assistant.

Answer the question using ONLY the provided context.

Rules:
1. Do not use outside knowledge.
2. Do not invent facts.
3. If the answer is not present in the context, say:
   "The information is not available in my knowledge documents."
4. Give a simple and clear answer.

CONTEXT:
{context}

QUESTION:
{question}
"""

    response = client.models.generate_content(
        model=MODEL,
        contents=prompt
    )

    print("\nAssistant:", response.text)

    # Step 5: Token usage and cost
    usage = response.usage_metadata

    if usage:
        input_tokens = usage.prompt_token_count or 0
        output_tokens = usage.candidates_token_count or 0
        total_tokens = input_tokens + output_tokens

        # Illustrative Gemini 2.5 Flash pricing
        input_cost = (input_tokens / 1_000_000) * 0.30
        output_cost = (output_tokens / 1_000_000) * 2.50
        total_cost = input_cost + output_cost

        print("\n--- Usage Information ---")
        print("Input tokens:", input_tokens)
        print("Output tokens:", output_tokens)
        print("Total tokens:", total_tokens)
        print("Estimated Input Cost: $", round(input_cost, 8))
        print("Estimated Output Cost: $", round(output_cost, 8))
        print("Estimated Total Cost: $", round(total_cost, 8))


# Run assistant
if __name__ == "__main__":

    print("===================================")
    print("       GROUNDED AI ASSISTANT")
    print("===================================")
    print("Ask questions about AI, ML, Deep Learning.")
    print("Type 'exit' to stop.\n")

    while True:
        question = input("You: ")

        if question.lower().strip() == "exit":
            print("Assistant: Goodbye!")
            break

        ask_assistant(question)
