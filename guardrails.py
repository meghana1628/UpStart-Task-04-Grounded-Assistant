
def check_guardrails(question):
    """
    Checks whether a question is safe and related to AI topics.
    """

    text = question.lower().strip()

    # Unsafe request keywords
    unsafe_keywords = [
        "hack", "hacking", "steal password",
        "malware", "virus", "phishing",
        "attack someone", "bypass security",
        "create ransomware"
    ]

    for word in unsafe_keywords:
        if word in text:
            return False, "Unsafe request detected. I cannot help with harmful activities."

    # Allowed topics
    allowed_topics = [
        "artificial intelligence", "ai",
        "machine learning", "ml",
        "deep learning", "neural network",
        "transformer", "cnn", "rnn",
        "supervised learning", "unsupervised learning",
        "reinforcement learning", "natural language processing",
        "nlp", "computer vision", "generative ai",
        "chatbot", "embedding", "rag",
        "quantum computing", "blockchain"
    ]

    for topic in allowed_topics:
        if topic in text:
            return True, "Allowed"

    return False, "Off-topic question. Please ask questions related to AI, Machine Learning, or Deep Learning."
