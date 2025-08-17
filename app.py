import streamlit as st
import os
import pytesseract
from PIL import Image
import pandas as pd
import docx
import textract
import PyPDF2
import requests
from dotenv import load_dotenv
import matplotlib.pyplot as plt
import seaborn as sns

#  MUST BE FIRST for Streamlit layout & icon
st.set_page_config(page_title="📊 Data Analyst Agent", layout="wide")

#   dark mode CSS
if os.path.exists("style.css"):
    with open("style.css") as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

#  Load .env key
load_dotenv()
TOGETHER_API_KEY = os.getenv("TOGETHER_API_KEY")

#  Memory buffer
if "history" not in st.session_state:
    st.session_state.history = []

#  App title
st.title("📊 Data Analyst Agent")
st.markdown("Upload a document, ask questions, and get intelligent answers with **Llama 🤖**")

#  Upload area
uploaded_file = st.file_uploader("📂 Upload your document", type=["txt", "pdf", "docx", "csv", "xlsx", "jpg", "jpeg", "png"])

#  Visualizations
def visualize_data(df):
    st.markdown("### 📈 Data Visualization")
    numeric_cols = df.select_dtypes(include=['int64', 'float64']).columns

    if len(numeric_cols) >= 2:
        fig, ax = plt.subplots()
        sns.heatmap(df[numeric_cols].corr(), annot=True, cmap="coolwarm", ax=ax)
        st.pyplot(fig)

    elif len(numeric_cols) == 1:
        fig, ax = plt.subplots()
        sns.histplot(df[numeric_cols[0]], kde=True, ax=ax)
        st.pyplot(fig)

    else:
        st.warning("⚠️ No numeric columns to visualize.")

#  File reading logic
def read_file(file):
    file_ext = os.path.splitext(file.name)[1].lower()

    if file_ext == '.txt':
        return file.read().decode('utf-8')

    elif file_ext == '.pdf':
        text = ''
        reader = PyPDF2.PdfReader(file)
        for page in reader.pages:
            text += page.extract_text() or ''
        return text

    elif file_ext == '.docx':
        doc = docx.Document(file)
        return '\n'.join([p.text for p in doc.paragraphs])

    elif file_ext == '.csv':
        return pd.read_csv(file)

    elif file_ext == '.xlsx':
        return pd.read_excel(file)

    elif file_ext in ['.jpg', '.jpeg', '.png']:
        img = Image.open(file)
        return pytesseract.image_to_string(img)

    else:
        try:
            return textract.process(file).decode('utf-8')
        except:
            return " Unsupported file or textract failed."

#  Ask Together.ai
def ask_llama(question, context):
    url = "https://api.together.xyz/v1/chat/completions"

    headers = {
        "Authorization": f"Bearer {TOGETHER_API_KEY}",
        "Content-Type": "application/json"
    }

    messages = [{"role": "system", "content": f"You are a helpful data analyst. Use the following document:\n{context[:4000]}"}]
    messages += st.session_state.history
    messages.append({"role": "user", "content": question})

    data = {
        "model": "meta-llama/Llama-4-Maverick-17B-128E-Instruct-FP8",
        "max_tokens": 1024,
        "temperature": 0.7,
        "messages": messages
    }

    response = requests.post(url, headers=headers, json=data)
    if response.status_code == 200:
        reply = response.json()["choices"][0]["message"]["content"]
        st.session_state.history.append({"role": "user", "content": question})
        st.session_state.history.append({"role": "assistant", "content": reply})
        return reply
    else:
        return f" API Error: {response.status_code}\n{response.text}"

#  Once file uploaded
if uploaded_file:
    st.success(f"✅ Uploaded: {uploaded_file.name}")
    extracted = read_file(uploaded_file)

    if isinstance(extracted, pd.DataFrame):
        st.markdown("### 📊 DataFrame Preview")
        st.dataframe(extracted.head())
        visualize_data(extracted)
        extracted_text = extracted.to_string()
    else:
        st.markdown("### 📄 Extracted Text")
        st.text(extracted[:1000])
        extracted_text = extracted

    # Ask a Question
    user_question = st.text_input("❓ Ask a question")
    if user_question:
        with st.spinner("🤔 Thinking..."):
            answer = ask_llama(user_question, extracted_text)
        st.markdown("### 🧠 Answer:")
        st.write(answer)

        #  Follow-up input
        follow_up = st.text_input("🔁 Ask follow-up", key="followup")
        if follow_up:
            with st.spinner("🔄 Analyzing follow-up..."):
                follow_up_answer = ask_llama(follow_up, extracted_text)
            st.markdown("### 🧠 Follow-up Answer:")
            st.write(follow_up_answer)
