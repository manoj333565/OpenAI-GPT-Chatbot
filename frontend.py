
import streamlit as st
from backened import ask_gpt

# Page configuration
st.set_page_config(
    page_title="GPT AI Assistant",
    page_icon="🤖",
    layout="centered"
)

# Custom CSS
st.markdown("""
<style>

/* Background */
.stApp {
    background: linear-gradient(135deg, #10172a, #1e1b4b);
    color: white;
}

/* Main container */
.block-container {
    max-width: 850px;
    padding-top: 2rem;
}

/* Heading */
.title {
    text-align: center;
    font-size: 42px;
    font-weight: bold;
    color: #a78bfa;
}

.subtitle {
    text-align: center;
    color: #cbd5e1;
    margin-bottom: 35px;
}

/* Input box */
.stTextArea textarea {
    background-color: #1e293b !important;
    color: white !important;
    border: 1px solid #6366f1 !important;
    border-radius: 12px !important;
    font-size: 16px;
}

/* Button */
.stButton button {
    width: 100%;
    height: 48px;
    background: linear-gradient(90deg, #6366f1, #a855f7);
    color: white;
    border: none;
    border-radius: 12px;
    font-size: 17px;
    font-weight: bold;
}

/* Response */
.response {
    background: #1e293b;
    padding: 20px;
    border-radius: 12px;
    border: 1px solid #6366f1;
    margin-top: 20px;
}

/* Footer */
.footer {
    text-align: center;
    color: #94a3b8;
    margin-top: 50px;
    font-size: 13px;
}

</style>
""", unsafe_allow_html=True)


# Sidebar
with st.sidebar:
    st.title("🤖 GPT Assistant")
    st.write("Your personal AI assistant.")
    st.divider()

    st.subheader("✨ Features")
    st.write("💬 Ask anything")
    st.write("🧠 Multiple GPT models")
    st.write("⚡ Quick responses")
    st.write("📚 Learn and explore")

    st.divider()
    st.caption("Powered by OpenAI")


# Main heading
st.markdown(
    '<div class="title">✨ GPT AI Assistant</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Ask anything. Learn anything. Create anything.</div>',
    unsafe_allow_html=True
)


# Model selection
models = [
    "gpt-5",
    "gpt-5-mini",
    "gpt-4.1",
    "gpt-4.1-mini",
    "gpt-4o",
    "gpt-4o-mini"
]

selected_model = st.selectbox(
    "🧠 Choose your GPT Model",
    models
)


# User question
user_input = st.text_area(
    "💬 Enter your question",
    placeholder="Example: Explain Generative AI in simple words...",
    height=130
)


# Ask button
if st.button("🚀 Generate Response"):

    if user_input.strip():

        try:
            with st.spinner("🤖 AI is thinking..."):

                response = ask_gpt(
                    model=selected_model,
                    prompt=user_input
                )

            st.markdown("### 💡 AI Response")

            with st.container(border=True):
                st.markdown(response)

        except Exception as e:
            st.error(f"Error: {e}")

    else:
        st.warning("Please enter a question!")


# Footer
st.markdown("""
<div class="footer">
    Built with ❤️ using Python, Streamlit and OpenAI
</div>
""", unsafe_allow_html=True)
