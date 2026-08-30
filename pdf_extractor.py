import fitz

def extract_file(pdf_path):
    doc = fitz.open(pdf_path)

    all_text=""
    for page in doc:
        text = page.get_text()
        all_text+=text
    return all_text


text = extract_file("/home/shreyjeet/Documents/SVP_Notes/Speech Processing - Introduction to the course.pdf")
print(text)
