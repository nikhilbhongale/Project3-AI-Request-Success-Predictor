from fastapi import FastAPI
from groq import Groq
from dotenv import load_dotenv
import os

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

app = FastAPI()

@app.get('/ask')
def ask_ai(question: str):
    response = client.chat.completions.create(
        model = "llama-3.1-8b-instant",
        messages = [
            {"role":"user", "content":question}
        ]
    )
    return {"answer": response.choices[0].message.content}