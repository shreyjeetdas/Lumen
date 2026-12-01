import os
import chromadb
from dotenv import load_dotenv
from groq import Groq
from openai import OpenAI

load_dotenv()


def generate(messages):
    provider = os.getenv("LLM_PROVIDER")

    if provider == "groq":
        client = Groq(api_key=os.getenv("GROQ_API_KEY"))
        model = "openai/gpt-oss-20b"

    elif provider == "ollama":
        client = OpenAI(
            base_url="http://localhost:11434/v1",
            api_key="ollama",  # Ollama ignores this, but the library needs a value
        )
        model = os.getenv("OLLAMA_MODEL")

    else:
        raise ValueError("Set LLM_PROVIDER to 'groq' or 'ollama' in your .env")

    response = client.chat.completions.create(model=model, messages=messages)
    return response.choices[0].message.content


# setup chromadb
chroma = chromadb.PersistentClient(path="./chroma_db")
collection = chroma.get_collection("lumen")

# ask a question in the terminal
query = input("Ask Lumen: ")

# retrieve
results = collection.query(query_texts=[query], n_results=3)
context = "\n".join(results["documents"][0])

# build messages
messages = [
    {
        "role": "system",
        "content": (
                    "You are Lumen, a study assistant. Use only the notes provided to answer. "
                    "If the answer is not in the notes, reply exactly: I couldn't find that in your notes. "
                    "Do not use outside knowledge, with ONE exception: if the student explicitly asks "
                    "for an example, answer in two labelled sections.\n"
                    "FROM YOUR NOTES: explain the topic using only the notes.\n"
                    "EXAMPLE (not from your notes): give one real-world example, in at most 4 sentences. "
                    "Use no numbers or technical details that are not in the notes.\n"
                    "If the notes contain nothing about the topic, skip both sections and give the refusal. "
                    "Keep the whole answer under 150 words."
        ),   
    },
    {"role": "user", "content": f"Notes:\n{context}\n\nQuestion: {query}"},
]

print(f"Lumen: {generate(messages)}")