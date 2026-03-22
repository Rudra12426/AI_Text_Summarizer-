"""import streamlit as st
from summarizer_model import summarize_text

# Page Config
st.set_page_config(page_title="AI Text Summarizer", page_icon="🧠")

# Title
st.title("🧠 AI Text Summarizer")

st.write("Paste your long text below and get a short summary using AI.")

# Input Text Box
input_text = st.text_area("Enter your text here:", height=250)

# Button
if st.button("Summarize"):

    if input_text.strip() == "":
        st.warning("⚠️ Please enter some text!")

    else:
        with st.spinner("⏳ Generating summary..."):
            summary = summarize_text(input_text)

        st.subheader("📌 Summary:")
        st.success(summary)
        """





import streamlit as st
import requests
from bs4 import BeautifulSoup
from PyPDF2 import PdfReader
from summarizer_model import summarize_text

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="AI Text Summarizer",
    page_icon="🤖",
    layout="wide"
)

# ---------------- SIDEBAR ----------------
st.sidebar.title("⚙️ Controls")

# Theme toggle
theme = st.sidebar.radio("🌗 Theme", ["Dark", "Light"])

# Clear chat
if st.sidebar.button("🗑️ Clear Chat"):
    st.session_state.messages = []

st.sidebar.markdown("---")

# PDF Upload
st.sidebar.subheader("📄 Upload PDF")
pdf_file = st.sidebar.file_uploader("Upload a PDF", type=["pdf"])

# URL Input
st.sidebar.subheader("🌐 Enter URL")
url = st.sidebar.text_input("Paste article URL")

# ---------------- THEME CSS ----------------
if theme == "Dark":
    bg_color = "#0e1117"
    text_color = "white"
    bot_color = "#2d2d2d"
else:
    bg_color = "#ffffff"
    text_color = "black"
    bot_color = "#f1f1f1"

st.markdown(f"""
<style>
body {{
    background-color: {bg_color};
    color: {text_color};
}}

.title {{
    text-align: center;
    font-size: 34px;
    font-weight: bold;
    margin-bottom: 20px;
}}

.user-bubble {{
    background-color: #1f77b4;
    padding: 12px;
    border-radius: 12px;
    margin: 10px 0;
    color: white;
    text-align: right;
    animation: fadeIn 0.3s ease-in;
}}

.bot-bubble {{
    background-color: {bot_color};
    padding: 12px;
    border-radius: 12px;
    margin: 10px 0;
    color: {text_color};
    text-align: left;
    animation: fadeIn 0.3s ease-in;
}}

@keyframes fadeIn {{
    from {{opacity: 0; transform: translateY(10px);}}
    to {{opacity: 1; transform: translateY(0);}}
}}
</style>
""", unsafe_allow_html=True)

# ---------------- TITLE ----------------
st.markdown('<div class="title">🤖 AI Text Summarizer</div>', unsafe_allow_html=True)

# ---------------- SESSION STATE ----------------
if "messages" not in st.session_state:
    st.session_state.messages = []

# ---------------- HELPER FUNCTIONS ----------------
def extract_pdf_text(file):
    reader = PdfReader(file)
    text = ""
    for page in reader.pages:
        text += page.extract_text() or ""
    return text


def extract_url_text(url):
    try:
        response = requests.get(url)
        soup = BeautifulSoup(response.text, "html.parser")
        paragraphs = soup.find_all("p")
        return " ".join([p.get_text() for p in paragraphs])
    except:
        return "Error fetching URL content."


# ---------------- DISPLAY CHAT ----------------
for msg in st.session_state.messages:
    if msg["role"] == "user":
        st.markdown(f'<div class="user-bubble">{msg["content"]}</div>', unsafe_allow_html=True)
    else:
        st.markdown(f'<div class="bot-bubble">{msg["content"]}</div>', unsafe_allow_html=True)

# ---------------- INPUT HANDLING ----------------
user_input = st.chat_input("💬 Paste text here...")

input_text = None

# Priority: Text > PDF > URL
if user_input:
    input_text = user_input

elif pdf_file is not None:
    input_text = extract_pdf_text(pdf_file)
    st.success("✅ PDF uploaded successfully!")

elif url:
    input_text = extract_url_text(url)
    st.success("✅ URL content extracted!")

# ---------------- PROCESS ----------------
if input_text:

    # Show only preview in chat
    preview = input_text[:300] + "..." if len(input_text) > 300 else input_text

    st.session_state.messages.append({
        "role": "user",
        "content": preview
    })

    with st.spinner("⏳ Generating summary..."):
        summary = summarize_text(input_text)

    st.session_state.messages.append({
        "role": "bot",
        "content": summary
    })

    st.markdown(f'<div class="bot-bubble">{summary}</div>', unsafe_allow_html=True)

    # ---------------- DOWNLOAD ----------------
    st.download_button(
        label="📥 Download Summary",
        data=summary,
        file_name="summary.txt",
        mime="text/plain"
    )