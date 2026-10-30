import requests
import numpy as np
from pathlib import Path 

# DEFINE AI MODELS 
OLLAMA = "http://localhost:11434"
EMBED_MODEL = "nomic-embed-text:latest"
CHAT_MODEL = "qwen3.5:0.8b"

# FUNCTIONS FOR OLLAMA TO CALL 
def embed(text):
    r = requests.post(f"{OLLAMA}/api/embed", json={"model": EMBED_MODEL, "input": text})
    return np.array(r.json()["embeddings"])

def ask_llm(prompt):
    r = requests.post(f"{OLLAMA}/api/chat", json={
        "model": CHAT_MODEL,
        "stream": False,
        "messages":[{
            "role":"user",
            "content":prompt
        }]
    })
    return r.json()["message"]["content"]

# print(ask_llm("What is the capital of France"))
# print(embed("What is the capital of France"))

# CHUNK THE INFORMATION

chunks=[]
for file in Path("docs").glob("*.md"):
    chunks += [p.strip() for p in file.read_text(encoding="utf-8").split("\n\n") if p.strip()]


# CONVERT CHUNKS TO VECTORS 
chunk_vectors = embed(chunks)
print(f"Indexed {len(chunks)} chunks\n")

# Retrieval
def retrieve(question, k=3):
    q = embed([question])[0]
    scores = chunk_vectors @ q / (np.linalg.norm(chunk_vectors, axis=1) * np.linalg.norm(q))
    return [chunks[i] for i in np.argsort(scores)[::-1][:k]]


# retrieve
# augment the prompt
# generate the response 

while True:
        question = input("Ask: ")
        context = "\n\n".join(retrieve(question))
        # print(context)
        prompt = f"""Answer the question using ONLY the context below.
            If the answer is not in the context, say "I don't know"

            Context:
            {context}

            Question:{question} """
        print("\n" + ask_llm(prompt) + "\n")