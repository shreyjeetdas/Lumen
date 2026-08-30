import fitz

def extract_file(pdf_path):
    doc = fitz.open(pdf_path)

    all_text=""
    for page in doc:
        text = page.get_text()
        all_text+=text
    return all_text


def chunk_text(text):
    chunks = text.split("\n")
    chunks = [chunk.strip() for chunk in chunks]
    chunks = [chunk for chunk in chunks if len(chunk) > 50]
    
    # remove repetitive noise
    chunks = [chunk for chunk in chunks if "JAYEETA" not in chunk]
    chunks = [chunk for chunk in chunks if "KIIT DU" not in chunk]

    return chunks

text = extract_file("/home/shreyjeet/Documents/SVP_Notes/Speech Processing - Introduction to the course.pdf")
chunks = chunk_text(text)
print(f"Total Chunks: {len(chunks)}")
print(f"First chunk:\n{chunks[0]}")
print(f"Second chunk:\n{chunks[1]}")