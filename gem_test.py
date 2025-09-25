import os
os.environ["GRPC_VERBOSITY"] = "NONE"
os.environ["GRPC_GOOGLE_CLOUD_DISABLE_ALTS"] = "1"

import google.generativeai as genai
from dotenv import load_dotenv
import os

# Load .env file (make sure GEMINI_API_KEY is stored there)
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

# Configure Gemini
genai.configure(api_key=api_key)

# Create a model instance
model = genai.GenerativeModel("gemini-2.5-pro")
input_sent=input("Enter Query")
# Send a test prompt
#response = model.generate_content("Hello Gemini! Can you introduce yourself in one line?")
response=model.generate_content(input_sent)
print("Response from Gemini:")
print(response.text)
