from fastapi import FastAPI
from ollama import Client

app = FastAPI()

client = Client(host="http://localhost:11434")


@app.get("/")
def home():
    return {"message": "Welcome to Vivek's Local AI API 🚀"}


@app.get("/ask")
def ask_ai(question: str):
    response = client.chat(
        model="llama3.2",
        messages=[
            {
                "role": "user",
                "content": question,
            }
        ],
    )

    return {
        "question": question,
        "answer": response["message"]["content"],
    }