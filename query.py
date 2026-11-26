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
query = "How much marks does the end semester carries?"

results = collection.query(
    query_texts=[query],
    n_results=3
)

retrieved = results['documents'][0]
context = "\n".join(retrieved)

print(context)
