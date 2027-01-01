
# Grounded AI Assistant

## Project Overview
Grounded AI Assistant is a Python-based AI application that answers questions using only the information available in its knowledge documents.

It uses the Google Gemini API to generate simple answers based on retrieved context.

## Features
- Answers questions about Artificial Intelligence, Machine Learning and Deep Learning.
- Retrieves information from knowledge documents.
- Prevents unsafe requests using guardrails.
- Rejects unrelated questions.
- Avoids generating answers when information is unavailable.
- Measures input tokens, output tokens and estimated API cost.
- Includes an evaluation dataset with scored results.

## Technologies Used
- Python
- Google Gemini API
- JSON
- python-dotenv

## Project Structure

```text
UpStart_Task_04_Grounded_Assistant/
│
├── documents/
│   ├── artificial_intelligence.txt
│   ├── machine_learning.txt
│   └── deep_learning.txt
│
├── evaluation/
│   ├── test_cases.json
│   └── results.json
│
├── main.py
├── guardrails.py
├── evaluator.py
├── requirements.txt
├── .env
├── .gitignore
└── README.md
```

## Installation and Setup

1. Clone or download this repository.
2. Install the required packages:

```bash
pip install -r requirements.txt
```

3. Create a `.env` file in the project folder.
4. Add your Gemini API key:

```env
GEMINI_API_KEY=your_api_key_here
```

5. Run the assistant:

```bash
python main.py
```

6. Run the evaluation:

```bash
python evaluator.py
```

## Evaluation Results

The project includes 12 test cases covering:
- Allowed questions
- Off-topic questions
- Unsafe questions
- Questions with unavailable knowledge

**Latest evaluation result:**
- Total Tests: 12
- Passed: 12
- Failed: 0
- Evaluation Score: 100%

Note: This score represents the project's rule-based evaluation checks. It does not represent a human evaluation of answer quality.

Detailed results are available in `evaluation/results.json`.

## Token Usage and Cost Tracking

The assistant measures:
- Input tokens
- Output tokens
- Total tokens
- Estimated input cost
- Estimated output cost
- Estimated total cost

Cost estimates use the pricing values configured in the source code. Actual API pricing may change.

## Safety and Guardrails

The assistant rejects unsafe requests and questions outside its supported topics. It also responds when the requested information is not available in its knowledge documents.

## Author
Anumula Meghana
