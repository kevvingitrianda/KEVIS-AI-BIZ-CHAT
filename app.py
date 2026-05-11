
import streamlit as st
import google.generativeai as genai
from pypdf import PdfReader

# ======================
# GEMINI CONFIG
# ======================

genai.configure(
    api_key="AIzaSyBXZb8Lpk62d4RAnLzdeR8p2BRbbIph7-0"
)

model = genai.GenerativeModel("gemini-1.5-flash")

# ======================
# READ PDF
# ======================

pdf_reader = PdfReader("Rangkuman_Lengkap_Indibiz.pdf")

pdf_text = ""

for page in pdf_reader.pages:
    pdf_text += page.extract_text()

# ======================
# UI
# ======================

st.set_page_config(
    page_title="Indibiz Customer Service",
    page_icon="🤖",
    layout="centered"
)

st.title("🤖 Indibiz AI Customer Service")

st.caption("Tanyakan seputar layanan Indibiz")

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

prompt = st.chat_input("Tulis pertanyaan...")

if prompt:

    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    with st.chat_message("user"):
        st.write(prompt)

    # ======================
    # PROMPT AI
    # ======================

    final_prompt = f"""
    Kamu adalah customer service resmi Indibiz.

    Jawab pertanyaan hanya berdasarkan data berikut:

    {pdf_text}

    Pertanyaan user:
    {prompt}
    """

    response = model.generate_content(final_prompt)

    reply = response.text

    st.session_state.messages.append({
        "role": "assistant",
        "content": reply
    })

    with st.chat_message("assistant"):
        st.write(reply)
