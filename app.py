
import streamlit as st
from generation import generate_answer

# ==================================================
# PAGE CONFIGURATION
# ==================================================

st.set_page_config(
    page_title="University Academic Assistant",
    page_icon="🎓",
    layout="centered"
)

# ==================================================
# SESSION STATE
# ==================================================

if "messages" not in st.session_state:
    st.session_state.messages = []

# ==================================================
# BLACK AND WHITE CHATGPT-STYLE DESIGN
# ==================================================

st.markdown("""
<style>

/* Main background */

.stApp,
[data-testid="stAppViewContainer"],
[data-testid="stMain"] {
    background: #000000 !important;
    color: #ffffff !important;
}

[data-testid="stHeader"] {
    background: #000000 !important;
}

/* Main content */

.main .block-container {
    max-width: 850px;
    padding-top: 35px;
    padding-bottom: 110px;
}

/* Heading */

h1 {
    color: #ffffff !important;
    font-size: 25px !important;
    font-weight: 650 !important;
    text-align: center;
}

.subtitle {
    color: #ffffff;
    text-align: center;
    font-size: 14px;
    line-height: 1.7;
    margin-bottom: 30px;
}

/* Remove message cards and avatars */

[data-testid="stChatMessage"] {
    background: transparent !important;
    border: none !important;
    box-shadow: none !important;
    padding: 5px 0 !important;
    margin: 0 auto 16px auto !important;
    max-width: 760px;
    width: 100%;
    color: #ffffff !important;
}

[data-testid="stChatMessageAvatar"] {
    display: none !important;
}

/* Assistant message */

[data-testid="stChatMessage"]:has(
    [data-testid="chatAvatarIcon-assistant"]
) {
    justify-content: flex-start !important;
}

[data-testid="stChatMessage"]:has(
    [data-testid="chatAvatarIcon-assistant"]
) [data-testid="stChatMessageContent"] {
    background: transparent !important;
    border: none !important;
    padding: 8px 0 !important;
    max-width: 100% !important;
}

/* User message */

[data-testid="stChatMessage"]:has(
    [data-testid="chatAvatarIcon-user"]
) {
    justify-content: flex-end !important;
}

[data-testid="stChatMessage"]:has(
    [data-testid="chatAvatarIcon-user"]
) [data-testid="stChatMessageContent"] {
    background: #000000 !important;
    border: 1px solid #ffffff !important;
    border-radius: 18px !important;
    padding: 10px 17px !important;
    width: fit-content !important;
    max-width: 75% !important;
}

/* Message text */

[data-testid="stChatMessage"] p,
[data-testid="stChatMessage"] li,
[data-testid="stChatMessage"] strong {
    color: #ffffff !important;
    font-size: 14px !important;
    line-height: 1.8 !important;
}

/* Remove unnecessary paragraph spacing */

[data-testid="stChatMessage"] p {
    margin-bottom: 5px !important;
}

/* Chat input */

[data-testid="stChatInput"] {
    background: #000000 !important;
    border: 1px solid #ffffff !important;
    border-radius: 18px !important;
    padding: 5px !important;
}

[data-testid="stChatInput"]:focus-within {
    border-color: #ffffff !important;
}

[data-testid="stChatInput"] textarea {
    background: #000000 !important;
    color: #ffffff !important;
    -webkit-text-fill-color: #ffffff !important;
    caret-color: #ffffff !important;
    font-size: 14px !important;
}

[data-testid="stChatInput"] textarea::placeholder {
    color: #ffffff !important;
    -webkit-text-fill-color: #ffffff !important;
    opacity: 1 !important;
}

[data-testid="stChatInput"] button {
    color: #ffffff !important;
    background: #000000 !important;
}

/* Spinner */

[data-testid="stSpinner"] {
    color: #ffffff !important;
}

/* Welcome screen */

.welcome {
    text-align: center;
    padding: 95px 15px 65px;
}

.welcome-icon {
    font-size: 35px;
    margin-bottom: 18px;
}

.welcome h2 {
    color: #ffffff !important;
    font-size: 25px;
    font-weight: 600;
}

.welcome p {
    color: #ffffff !important;
    font-size: 14px;
    line-height: 1.9;
}

/* Footer */

.footer {
    color: #ffffff;
    text-align: center;
    font-size: 11px;
    padding: 20px 0;
}

/* Mobile */

@media (max-width: 768px) {

    .main .block-container {
        padding: 20px 14px 100px;
    }

    h1 {
        font-size: 21px !important;
    }

    [data-testid="stChatMessage"]:has(
        [data-testid="chatAvatarIcon-user"]
    ) [data-testid="stChatMessageContent"] {
        max-width: 90% !important;
    }

    .welcome {
        padding: 65px 10px 40px;
    }
}

</style>
""", unsafe_allow_html=True)

# ==================================================
# HEADER
# ==================================================

st.title("University Academic Information Assistant")

st.markdown("""
<div class="subtitle">
    Ask about academic regulations, CSE syllabus,
    and admission guidelines.
</div>
""", unsafe_allow_html=True)

# ==================================================
# WELCOME SCREEN
# ==================================================

if not st.session_state.messages:

    st.markdown("""
    <div class="welcome">
        <div class="welcome-icon">🎓</div>
        <h2>How can I help you today?</h2>
        <p>
            Ask me about your university's academic information.
            <br>
            I will answer using the available knowledge documents.
        </p>
    </div>
    """, unsafe_allow_html=True)

# ==================================================
# DISPLAY CONVERSATION
# ==================================================

for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# ==================================================
# USER INPUT
# ==================================================

question = st.chat_input("Ask your academic question...")

if question:

    # Save user question

    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):
        st.markdown(question)

    # Generate answer

    with st.chat_message("assistant"):

        with st.spinner("Generating answer..."):

            try:
                answer = generate_answer(question)

            except Exception as error:
                answer = f"Error: {error}"

        st.markdown(answer)

    # Save assistant response

    st.session_state.messages.append({
        "role": "assistant",
        "content": answer
    })

# ==================================================
# FOOTER
# ==================================================

st.markdown("""
<div class="footer">
    University Academic Information Assistant · RAG-Based System
</div>
""", unsafe_allow_html=True)
