import pymupdf

def extract_file(pdf_path):
    doc = pymupdf.open(pdf_path)
    pages = []
    for page in doc:
        text = page.get_text()
        if text:
            pages.append(text)
    return pages


def clean_page(text):
    lines = [
        l for l in text.split("\n")
        if "JAYEETA" not in l and "KIIT DU" not in l and l.strip() != "IT DU"
    ]
    return "\n".join(lines)

text = extract_file("/home/shreyjeet/Documents/SVP_Notes/Speech Processing - Introduction to the course.pdf")
