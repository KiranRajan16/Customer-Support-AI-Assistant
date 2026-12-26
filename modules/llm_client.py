import os

from dotenv import load_dotenv
from groq import Groq

#load environment variables
load_dotenv()

#Retrieve API Key
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

if not GROQ_API_KEY:
    raise ValueError(
        "Groq API key not found. Please configure it in the .env file."
    )

#Initialize the Groq client
client = Groq(api_key=GROQ_API_KEY)

def get_groq_client():
    return client