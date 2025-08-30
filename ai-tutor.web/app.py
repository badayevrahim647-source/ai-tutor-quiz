import streamlit as st # type: ignore
import json
import pandas as pd # type: ignore
import os

QUESTIONS_FILE = "questions.json"
SCORES_FILE = "scores.csv"

# Load questions
def load_questions():
    with open(QUESTIONS_FILE, "r", encoding="utf-8") as f:
        return json.load(f)

# Save score to CSV
def save_score(name, score):
    if os.path.exists(SCORES_FILE):
        df = pd.read_csv(SCORES_FILE)
    else:
        df = pd.DataFrame(columns=["Name", "Score"])
    # Append new score
    df = pd.concat([df, pd.DataFrame([[name, score]], columns=["Name", "Score"])], ignore_index=True)
    df.to_csv(SCORES_FILE, index=False)

# Main app
def main():
    st.title("🎓 AI Tutor Quiz - Reading Section with Scores")
    name = st.text_input("Enter your name:")

    questions = load_questions()
    if not questions:
        st.warning("No questions to display.")
        return

    # Initialize session state
    if 'q_index' not in st.session_state:
        st.session_state.q_index = 0
    if 'score' not in st.session_state:
        st.session_state.score = 0

    if name:
        if st.session_state.q_index < len(questions):
            q = questions[st.session_state.q_index]
            st.subheader(f"Q{st.session_state.q_index + 1}: {q['question']}")
            user_answer = st.radio("Select your answer:", q["options"])

            if st.button("Submit"):
                correct = q["answer"]
                if user_answer.startswith(correct):
                    st.success("✅ Correct!")
                    st.session_state.score += 1
                else:
                    st.error(f"❌ Wrong! Correct answer: {correct}")
                st.session_state.q_index += 1
                st.experimental_rerun()
        else:
            st.success(f"🎉 Quiz Finished! {name}, your score: {st.session_state.score}/{len(questions)}")
            save_score(name, st.session_state.score)
            
            # Display leaderboard
            if os.path.exists(SCORES_FILE):
                df = pd.read_csv(SCORES_FILE)
                st.subheader("🏆 Leaderboard (Top 10)")
                st.dataframe(df.sort_values(by="Score", ascending=False).head(10))

            if st.button("Restart Quiz"):
                st.session_state.q_index = 0
                st.session_state.score = 0
                st.experimental_rerun()
    else:
        st.info("Please enter your name to start the quiz.")

if __name__ == "__main__":
    main()
