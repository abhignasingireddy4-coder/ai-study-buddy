def create_flashcards(text):
    try:
        # Normally calls OpenAI API
        return [
            {"term": "AI", "definition": "Simulation of human intelligence by machines"},
            {"term": "Machine Learning", "definition": "Algorithms that improve automatically through experience"},
            {"term": "NLP", "definition": "Natural Language Processing — teaching computers to understand human language"}
        ]
    except Exception:
        return []
