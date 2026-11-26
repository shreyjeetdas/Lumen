import chromadb
import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

#setup groq
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

#setup chromadb
chroma = chromadb.PersistentClient(path="./chroma_db")
collection = chroma.get_collection("lumen") #get_collection → connects to the existing one with your 56 chunks

#asking a query
query = "What's the capital France?"

results = collection.query(
    query_texts=[query],
    n_results=3
)

retrieved = results['documents'][0]
context = "\n".join(retrieved)

response = client.chat.completions.create(
    model="openai/gpt-oss-20b",
    messages=[
        {
            "role": "system",
            "content": (
                        "You are Lumen, a study assistant. Answer using only the notes provided. "
                        "If the answer is not in the notes, say 'I couldn't find that in your notes.' "
                        "Do not use outside knowledge."
            )
        },
        {
            "role": "user",
            "content": f"Notes:\n{context}\n\nQuestion: {query}"
        }
    ]
)

print(f"Lumen: {response.choices[0].message.content}")