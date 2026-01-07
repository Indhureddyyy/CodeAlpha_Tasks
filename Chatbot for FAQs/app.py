import streamlit as st
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from faqs import faqs

# Page setup
st.set_page_config(page_title="FAQ Chatbot", layout="centered")
st.title("🤖 FAQ Chatbot")
st.caption("An AI-powered FAQ assistant using NLP & cosine similarity")

# Initialize chat history
if "chat" not in st.session_state:
    st.session_state.chat = []

# Prepare FAQ data
questions = list(faqs.keys())
answers = list(faqs.values())

vectorizer = TfidfVectorizer(stop_words="english")
question_vectors = vectorizer.fit_transform(questions)

# Display chat history
for sender, message in st.session_state.chat:
    if sender == "user":
        st.markdown(f"🧑 **You:** {message}")
    else:
        st.markdown(f"🤖 **Bot:** {message}")

st.markdown("---")

# ✅ Use Streamlit FORM (professional solution)
with st.form(key="chat_form", clear_on_submit=True):
    col1, col2 = st.columns([6, 1])

    with col1:
        user_input = st.text_input(
            "",
            placeholder="Type your message...",
            label_visibility="collapsed"
        )

    with col2:
        send = st.form_submit_button("⬆", use_container_width=True)

    if send and user_input.strip():
        st.session_state.chat.append(("user", user_input))

        user_vector = vectorizer.transform([user_input])
        similarity = cosine_similarity(user_vector, question_vectors)
        best_match = similarity.argmax()
        confidence = similarity[0][best_match]

        if confidence > 0.25:
            reply = answers[best_match]
        else:
            reply = "Sorry, I couldn't find a relevant answer."

        st.session_state.chat.append(("bot", reply))
