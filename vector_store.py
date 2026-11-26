import chromadb
from pdf_extractor import extract_file, clean_page

def store_in_chromadb(pdf_path):

    # Step 1 - extract and chunk
    pages = extract_file(pdf_path)
    chunks = [clean_page(p) for p in pages]
    
    # Step 2 - create ChromaDB collection
    client = chromadb.PersistentClient(path="./chroma_db")
    collection = client.create_collection("lumen")
    
    # Step 3 - generate IDs
    ids = [f"chunk_{i}" for i in range(len(chunks))]
    
    # Step 4 - store
    collection.add(documents=chunks, ids=ids)
    
    print(f"Stored {len(chunks)} chunks in ChromaDB")
    return collection

store_in_chromadb("/home/shreyjeet/Documents/SVP_Notes/Speech Processing - Introduction to the course.pdf")