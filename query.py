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

    response = client.chat.completions.create(
        model=model, messages=messages, temperature=0
    )
    return response.choices[0].message.content

EXAMPLE_PHRASES = [
    "with a real-world example", "with a real world example",
    "with an example", "with example",
    "give me an example of", "real-world example", "real world example",
    "an example", "example",
]

def strip_example_request(text):
    cleaned = text.lower()
    for phrase in EXAMPLE_PHRASES:
        cleaned = cleaned.replace(phrase, "")
    return " ".join(cleaned.split()).strip(" .?,")

# setup chromadb
chroma = chromadb.PersistentClient(path="./chroma_db")
collection = chroma.get_collection("lumen")

# ask a question in the terminal
query = input("Ask Lumen: ")
wants_example = "example" in query.lower()     # decide from the ORIGINAL question
topic = strip_example_request(query) or query  # "explain speech processing"

# retrieve
results = collection.query(query_texts=[topic], n_results=3)
context = "\n".join(results["documents"][0])

# Call 1: answer from the notes only
notes_messages = [
    {
        "role": "system",
        "content": (
            "You are Lumen, a study assistant. Use only the notes provided to answer. "
            "If the answer is not in the notes, reply exactly: I couldn't find that in your notes. "
            "Never give examples, applications or analogies, even if the student asks for one. "
            "Another step handles examples, so ignore that part of the question. "
            "Only state facts that appear in the notes; do not add anything else. "
            "Keep the answer under 100 words."
        ),
    },
    {"role": "user", "content": f"Notes:\n{context}\n\nQuestion: {topic}"},
]

notes_answer = generate(notes_messages)
print("\nFROM YOUR NOTES:")
print(notes_answer)

# Call 2: real-world example, only if asked and only if call 1 did not refuse
refused = "find that in your notes" in notes_answer.lower()

if wants_example and not refused:
    example_messages = [
        {
            "role": "system",
            "content": (
                "You are Lumen, a study assistant. "
                "Give ONE simple real-world example of the topic the student names. "
                "Use at most 3 sentences. "
                "Do not include specific numbers, statistics or technical specifications. "
                "Do not repeat a definition; only describe the example."
            ),
        },
        {"role": "user", "content": f"Topic: {topic}"},
    ]
    example_answer = generate(example_messages)
    print("\nEXAMPLE (not from your notes):")
    print(example_answer)
