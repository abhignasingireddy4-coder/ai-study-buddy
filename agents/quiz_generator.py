def generate_quiz(text):
    try:
        # Normally calls OpenAI API
        return [
            {
                "question": "What is Artificial Intelligence?",
                "options": ["A fruit", "A machine simulation of intelligence", "A sport"],
                "correct": "A machine simulation of intelligence"
            },
            {
                "question": "Which of these is a key area of AI?",
                "options": ["Machine Learning", "Cooking", "Painting"],
                "correct": "Machine Learning"
            }
        ]
    except Exception:
        return []
