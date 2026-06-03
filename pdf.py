from pypdf import PdfReader, PdfWriter;

reader = PdfReader("data/sample.pdf");

text = "";

for page in reader.pages:
    text += page.extract_text();

# print(len(text))

chunk_size = 100;

chunks = [
    text[i:i+chunk_size]
    for i in range(0, len(text), chunk_size)
    ]

# print(len(chunks))
# print(chunks[0])

print(repr(text))