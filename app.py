import streamlit as st
import requests
from bs4 import BeautifulSoup
import google.generativeai as genai
from dotenv import load_dotenv
import os

# Load API key securely
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")
genai.configure(api_key=api_key)

# Create Gemini model
model = genai.GenerativeModel("gemini-pro")

# Function to scrape webpage
def scrape_website(url):
    try:
        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                          "AppleWebKit/537.36 (KHTML, like Gecko) "
                          "Chrome/120.0.0.0 Safari/537.36"
        }
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
        soup = BeautifulSoup(response.text, "html.parser")

        paragraphs = [p.get_text() for p in soup.find_all("p")]
        text_content = " ".join(paragraphs)
        return text_content[:5000]  # limit for Gemini
    except Exception as e:
        return f"Error scraping site: {e}"


# Function to ask Gemini
def ask_gemini(question, context):
    prompt = f"""
    You are a chatbot. Use the following webpage content to answer the question.

    Context:
    {context}

    Question: {question}
    """
    response = model.generate_content(prompt)
    return response.text

# Streamlit UI
st.title("🌐 Web Scraping Chatbot")
st.write("Ask a question, provide a website link, and I'll fetch & summarize.")

url = st.text_input("Enter website URL:")
question = st.text_input("Ask your question:")

if st.button("Get Answer"):
    if url and question:
        st.write("🔍 Scraping website...")
        scraped_data = scrape_website(url)

        if scraped_data.startswith("Error"):
            st.error(scraped_data)
        else:
            st.write("🤖 Generating answer...")
            answer = ask_gemini(question, scraped_data)
            st.success(answer)
    else:
        st.warning("Please provide both URL and question.")
