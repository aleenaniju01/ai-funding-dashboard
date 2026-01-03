import os
from dotenv import load_dotenv
from openai import OpenAI
from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware

# -----------------------------
# Setup
# -----------------------------
load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

app = FastAPI()

# Enable CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# -----------------------------
# Load documents (RAG dataset)
# -----------------------------
DOCS_PATH = "data/docs"
MAX_CHUNK_SIZE = 200
chunks = []

for filename in os.listdir(DOCS_PATH):
    if filename.endswith(".txt"):
        with open(os.path.join(DOCS_PATH, filename), "r", encoding="utf-8") as f:
            text = f.read().strip()
            for i in range(0, len(text), MAX_CHUNK_SIZE):
                chunks.append(text[i:i + MAX_CHUNK_SIZE])

# -----------------------------
# Chat memory
# -----------------------------
chat_history = []

# -----------------------------
# Request model
# -----------------------------
class QuestionRequest(BaseModel):
    question: str

# -----------------------------
# API endpoint
# -----------------------------
@app.post("/ask")
def ask_ai(request: QuestionRequest):
    question = request.question

    # Save user message
    chat_history.append({"role": "user", "content": question})

    # Retrieval
    q_words = set(question.lower().split())
    relevant_chunks = [
        chunk for chunk in chunks
        if q_words & set(chunk.lower().split())
    ]

    use_docs = bool(relevant_chunks)
    context = "\n\n".join(relevant_chunks[:3]) if use_docs else ""

    # System prompt (hybrid mini-ChatGPT)
    system_prompt = (
        "You are a helpful multilingual AI assistant. "
        "Always reply in the same language as the user. "
    )

    if use_docs:
        system_prompt += (
            "Use the provided document context to answer accurately. "
            "Do not hallucinate."
        )

    messages = [{"role": "system", "content": system_prompt}]
    messages.extend(chat_history)

    if context:
        messages.append({
            "role": "user",
            "content": f"DOCUMENT CONTEXT:\n{context}"
        })

    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=messages
    )

    answer = response.choices[0].message.content

    # Save AI response
    chat_history.append({"role": "assistant", "content": answer})

    return {"answer": answer}
