def track_progress(user_score, total_questions):
    accuracy = (user_score / total_questions) * 100
    if accuracy > 80:
        return "Excellent work! Keep it up!"
    elif accuracy > 50:
        return "Good progress! Try revising the missed topics."
    else:
        return "Don’t worry, review the summaries and try again!"
