import streamlit as st
import fitz  # PyMuPDF
import csv
import os
from datetime import datetime
import pandas as pd

# --- Agents (dummy placeholders for now) ---
from agents.summarizer import summarize_text
from agents.quiz_generator import generate_quiz
from agents.flashcard import create_flashcards
from agents.progress_tracker import track_progress

st.title("AI Study Buddy 📚")

# ✅ Only ONE file uploader, with a unique key
uploaded_file = st.file_uploader("Upload your study material (PDF)", type="pdf", key="pdf_uploader")

if uploaded_file is not None:
    # Extract text from PDF
    pdf_doc = fitz.open(stream=uploaded_file.read(), filetype="pdf")
    text = ""
    for page in pdf_doc:
        text += page.get_text()

    # --- Summary Section ---
    st.subheader("Summary")
    st.write(summarize_text(text))

    # --- Quiz Section ---
    st.subheader("Quiz")

    if "quiz_attempts" not in st.session_state:
        st.session_state.quiz_attempts = 0

    quiz = [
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

    score = 0
    for i, q in enumerate(quiz):
        st.write(f"Q{i+1}: {q['question']}")
        answer = st.radio("Choose an answer:", q["options"], key=f"q{i}_{st.session_state.quiz_attempts}")
        if answer == q["correct"]:
            st.success("✅ Correct!")
            score += 1
        else:
            st.error("❌ Incorrect")

    # Progress tracker
    st.subheader("Progress Tracker")
    if score == len(quiz):
        st.success("Great job! You got everything right!")
    else:
        st.info("Don’t worry, review the summaries and try again!")

    # Save score to CSV
    results_file = "quiz_scores.csv"
    fieldnames = ["timestamp", "attempt", "score", "total"]

    if st.button("Save Score"):
        file_exists = os.path.isfile(results_file)
        with open(results_file, mode="a", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            if not file_exists:
                writer.writeheader()
            writer.writerow({
                "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                "attempt": st.session_state.quiz_attempts,
                "score": score,
                "total": len(quiz)
            })
        st.success("✅ Score saved to quiz_scores.csv")

    # Retry button
    if st.button("Retry Quiz"):
        st.session_state.quiz_attempts += 1

    # Show progress chart if file exists
    if os.path.isfile(results_file):
        st.subheader("📈 Progress Over Time")
        df = pd.read_csv(results_file)
        df["accuracy (%)"] = (df["score"] / df["total"]) * 100
        st.line_chart(df["accuracy (%)"])
        st.dataframe(df)

    # --- Flashcards Section ---
    st.subheader("Flashcards")

    flashcards = [
        {"term": "AI", "definition": "Simulation of human intelligence by machines"},
        {"term": "Machine Learning", "definition": "Algorithms that improve automatically through experience"},
        {"term": "NLP", "definition": "Natural Language Processing — teaching computers to understand human language"}
    ]

    for card in flashcards:
        with st.expander(card["term"]):
            st.write(card["definition"])

    # --- Progress Tracker Agent Output ---
    st.subheader("Agent Progress Tracker")
    st.write(track_progress(score, len(quiz)))
