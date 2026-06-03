import streamlit as st
import requests
import uuid
import uuid
# ==========================================
# PAGE CONFIG
# ==========================================

st.set_page_config(
    page_title="Enterprise AI Assistant",
    page_icon="🤖",
    layout="centered"
)

# ==========================================
# CSS
# ==========================================

st.markdown("""
<style>

#MainMenu {visibility: hidden;}
footer {visibility: hidden;}
header {visibility: hidden;}

.stApp {
    background-color: #0f172a; /* Dark navy background */
    font-family: 'Segoe UI', sans-serif;
    color: #f1f5f9; /* Light text */
}

/* Titles */
.main-title {
    text-align: center;
    font-size: 38px;
    font-weight: bold;
    color: #f8fafc; /* White */
    margin-top: 10px;
}

.sub-title {
    text-align: center;
    color: #94a3b8; /* Muted gray */
    margin-bottom: 30px;
}

/* Chat container */
.chat-container {
    padding-bottom: 100px;
}

/* USER MESSAGE */
.user-message {
    background-color: #2563eb; /* Blue bubble */
    color: white;
    padding: 12px 16px;
    border-radius: 18px 18px 0px 18px;
    margin-bottom: 15px;
    margin-left: 25%;
    font-size: 15px;
    box-shadow: 0 2px 6px rgba(0,0,0,0.4);
}

/* BOT MESSAGE */
.bot-message {
    background-color: #1e293b; /* Dark gray bubble */
    color: #f1f5f9;
    padding: 14px 16px;
    border-radius: 18px 18px 18px 0px;
    margin-bottom: 15px;
    margin-right: 25%;
    border: 1px solid #334155;
    font-size: 15px;
    box-shadow: 0 2px 6px rgba(0,0,0,0.4);
}

/* INTENT TAG */
.intent {
    margin-top: 10px;
    display: inline-block;
    padding: 4px 10px;
    background: #334155; /* Darker pill */
    color: #38bdf8; /* Cyan text */
    border-radius: 999px;
    font-size: 11px;
    font-weight: 600;
}

</style>
""", unsafe_allow_html=True)

# ==========================================
# API URL
# ==========================================

API_URL = "http://127.0.0.1:8000/api/v1/chat/chat"

# ==========================================
# SESSION
# ==========================================

if "messages" not in st.session_state:
    st.session_state.messages = []

if "session_id" not in st.session_state:
    st.session_state.session_id = str(uuid.uuid4())

if "conversation_id" not in st.session_state:
    st.session_state.conversation_id = str(uuid.uuid4())

# ==========================================
# HEADER
# ==========================================

st.markdown(
    '<div class="main-title">🤖 Enterprise AI Assistant</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="sub-title">Smart AI support for orders, refunds and policies</div>',
    unsafe_allow_html=True
)

# ==========================================
# CHAT MESSAGES
# ==========================================

st.markdown('<div class="chat-container">', unsafe_allow_html=True)

for message in st.session_state.messages:

    if message["role"] == "user":

        st.markdown(
            f"""
            <div class="user-message">
                {message["content"]}
            </div>
            """,
            unsafe_allow_html=True
        )

    else:

        st.markdown(
            f"""
            <div class="bot-message">

                {message["content"]}

                

            </div>
            """,
            unsafe_allow_html=True
        )

st.markdown("</div>", unsafe_allow_html=True)

# ==========================================
# INPUT
# ==========================================

prompt = st.chat_input("Ask your question...")

# ==========================================
# SEND MESSAGE
# ==========================================
if prompt:

    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    payload = {
        "user_id": "101",
        "session_id": st.session_state.session_id,
        "conversation_id": st.session_state.conversation_id,
        "request_id": str(uuid.uuid4()),
        "message": prompt
    }

    try:

        response = requests.post(
            API_URL,
            json=payload,
            timeout=120
        )

        response.raise_for_status()

        data = response.json()

        assistant_response = data.get(
            "response",
            "Unable to process request."
        )

        assistant_intent = data.get(
            "intent",
            "UNKNOWN"
        )

    except Exception as e:

        assistant_response = str(e)
        assistant_intent = "ERROR"

    st.session_state.messages.append({
        "role": "assistant",
        "content": assistant_response,
        "intent": assistant_intent
    })

    st.rerun()