def summarize_text(text):
    try:
        # Normally calls OpenAI API
        return "This is a placeholder summary of your uploaded notes. The real summary will appear once API quota is available."
    except Exception:
        return "Summary unavailable (API quota exceeded)."
