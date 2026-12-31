import streamlit as st
from langchain.chat_models import init_chat_model
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage
from dotenv import load_dotenv
from pathlib import Path
import os

# ---------------------------------------
# 1. PAGE CONFIGURATION
# ---------------------------------------

st.set_page_config(
    page_title="Campus AI",
    page_icon="🎓",
    layout="wide"
)

# ---------------------------------------
# 2. CUSTOM CSS - CAMPUS AI LIGHT THEME
# ---------------------------------------

st.markdown("""
<style>

/* Main application background */
.stApp {
    background: #F8F9FE;
    color: #26304A;
}

/* Main content */
.block-container {
    padding-top: 2.5rem;
    padding-bottom: 2rem;
    max-width: 1100px;
}

/* Main heading */
.main-title {
    font-size: 38px;
    font-weight: 800;
    color: #6546C8;
    letter-spacing: -1px;
}

/* Subtitle */
.subtitle {
    color: #64748B;
    font-size: 16px;
    margin-top: 8px;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background: #F0EDFF;
    border-right: 1px solid #E3DDF8;
}

[data-testid="stSidebar"] h1 {
    color: #6546C8;
}

/* Chat messages */
[data-testid="stChatMessage"] {
    background: #FFFFFF;
    border: 1px solid #E8EAF2;
    border-radius: 16px;
    padding: 16px;
    margin-bottom: 12px;
    box-shadow: 0 2px 8px rgba(50, 50, 90, 0.04);
}

/* Chat input */
[data-testid="stChatInput"] {
    background: #FFFFFF;
    border: 1px solid #D9D4EE;
    border-radius: 16px;
}

/* Input text */
[data-testid="stChatInput"] textarea {
    color: #26304A !important;
}

/* Buttons */
.stButton > button {
    background: #FFFFFF;
    color: #6546C8;
    border: 1px solid #DCD5F5;
    border-radius: 12px;
    font-weight: 600;
    padding: 10px;
    transition: 0.2s ease;
}

.stButton > button:hover {
    background: #EDE9FE;
    color: #4935A8;
    border-color: #A99AE8;
}

/* Info cards */
[data-testid="stAlert"] {
    background: #FFFFFF;
    border-radius: 14px;
    border: 1px solid #E4E7F0;
}

/* General text */
.stMarkdown, p, li {
    color: #354052;
}

/* Dividers */
hr {
    border-color: #E5E7F0;
}

/* Links */
a {
    color: #6546C8 !important;
}

</style>
""", unsafe_allow_html=True)

# ---------------------------------------
# 3. LOAD GROQ API KEY
# ---------------------------------------

env_path = Path(__file__).resolve().parents[2] / ".env"

load_dotenv(env_path, override=True)

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    st.error("Groq API key not found. Check your .env file.")

# ---------------------------------------
# 4. INITIALIZE AI MODEL
# ---------------------------------------

@st.cache_resource
def get_model():

    return init_chat_model(
        "openai/gpt-oss-120b",
        model_provider="groq"
    )

# ---------------------------------------
# 5. SESSION STATE
# ---------------------------------------

if "messages" not in st.session_state:
    st.session_state.messages = []

if "chat_count" not in st.session_state:
    st.session_state.chat_count = 1

# ---------------------------------------
# 6. SIDEBAR
# ---------------------------------------

with st.sidebar:

    st.title("🎓 Campus AI")

    st.caption("Your Smart AI Learning Companion")

    st.divider()

    # New Chat Button
    if st.button("➕ New Chat", use_container_width=True):

        st.session_state.messages = []

        st.session_state.chat_count += 1

        st.rerun()

    st.subheader("💬 Current Chat")

    st.caption(f"Chat {st.session_state.chat_count}")

    if st.session_state.messages:

        st.caption("Conversation in progress")

    else:

        st.caption("Start a new conversation!")

    st.divider()

    st.markdown("### 👋 Hello! Welcome to Campus AI.")
    st.write("Your personal AI companion for learning, coding and exploring technology.")

    st.divider()

    st.markdown("### ⚙️ Technology")

    st.write("• LangChain")
    st.write("• Groq AI")
    st.write("• Streamlit")

    st.divider()

    st.caption("Developed for KIT 🎓")

# ---------------------------------------
# 7. MAIN CHAT AREA
# ---------------------------------------

st.markdown(
    '<div class="main-title">🎓 Campus AI Assistant</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Ask anything. Learn something new.</div>',
    unsafe_allow_html=True
)

st.divider()

# ---------------------------------------
# 8. WELCOME SCREEN
# ---------------------------------------

if not st.session_state.messages:

    st.markdown("### 👋 Welcome to Campus AI!")

    st.write(
        "Hello! I am your AI learning assistant. "
        "How can I help you today?"
    )

    col1, col2 = st.columns(2)

    with col1:

        st.info("💡 Learn Generative AI")

        st.info("🐍 Ask Python questions")

    with col2:

        st.info("📚 Understand programming")

        st.info("🚀 Explore new technologies")

# ---------------------------------------
# 9. DISPLAY CHAT HISTORY
# ---------------------------------------

for message in st.session_state.messages:

    if isinstance(message, HumanMessage):

        role = "user"

    else:

        role = "assistant"

    with st.chat_message(role):

        st.markdown(message.content)

# ---------------------------------------
# 10. CHAT INPUT
# ---------------------------------------

prompt = st.chat_input("Message Campus AI...")

if prompt:

    if not api_key:

        st.error(
            "Groq API key not found. "
            "Please check your .env file."
        )

        st.stop()

    # Display user message

    st.session_state.messages.append(
        HumanMessage(content=prompt)
    )

    with st.chat_message("user"):

        st.markdown(prompt)

    # Generate AI response

    with st.chat_message("assistant"):

        with st.spinner("Campus AI is thinking..."):

            try:

                model = get_model()

                messages = [

                    SystemMessage(
                        content=(
                            "You are Campus AI, a helpful "
                            "AI learning assistant for KIT students. "
                            "Explain concepts clearly and simply."
                        )
                    )

                ] + st.session_state.messages

                response = model.invoke(messages)

                answer = response.content

                st.markdown(answer)

                st.session_state.messages.append(
                    AIMessage(content=answer)
                )

            except Exception as e:

                st.error(f"Something went wrong: {e}")

                # Remove failed user message
                st.session_state.messages.pop()
