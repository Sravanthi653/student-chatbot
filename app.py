import streamlit as st

st.title("AI Chatbot for Student Queries")

user_input = st.text_input("Ask your question:")

responses = {
    "admission": "Admissions are open for 2026.",
    "fees": "The course fee is ₹50,000 per year.",
    "placements": "Top companies visit for placements.",
    "internship": "Internship support is available.",
    "courses": "Courses available are AI, Data Science, and Python."
}

if user_input:
    found = False
    for key in responses:
        if key in user_input.lower():
            st.write(responses[key])
            found = True
            break

    if not found:
        st.write("Sorry, I don't understand the question.")