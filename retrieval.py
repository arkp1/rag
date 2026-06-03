import chromadb
from pypdf import PdfReader
import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

chroma_client = chromadb.PersistentClient(path="./chroma_db") #persistent client, data will be stored in the specified path


try:
    chroma_client.delete_collection("collection")
except:
    pass


collections = chroma_client.get_or_create_collection(name="collection");

pdf_folder = "data/"

for filename in os.listdir(pdf_folder):
    if filename.endswith(".pdf"):
        pdf_path = os.path.join(
            pdf_folder,
            filename
        )
        reader = PdfReader(pdf_path);
                         

# reader = PdfReader("data/Java.pdf");

    text = "";

    for page in reader.pages:
        text += page.extract_text();

    chunk_size = 500;

    chunks = [
        text[i:i+chunk_size]
        for i in range(0, len(text), chunk_size)
        ]

    metadatas = []

    for i, chunk in enumerate(chunks):
        metadatas.append (
        {
                "source" : filename,
                "chunk" : i
        }       
        )

    collections.add(
        documents=chunks,
        ids = [f"{filename}_id_{i}" for i in range(len(chunks))],
        metadatas=metadatas
    )   

question = input("Ask your question: ");

results = collections.query(
    query_texts=[question],
    n_results=6
)

print(results["metadatas"][0])
print(results["embeddings"])
print(results["distances"][0])


retrieved_docs = results["documents"][0];

context = "\n\n".join(retrieved_docs);

prompt = f"""
You are a document question answering assistant.

Answer ONLY using the provided context.

If the answer is not present in the context,
respond exactly:

"I could not find that information in the document."

Context:
{context}

Question:
{question}
"""



api_key = os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)

response = client.models.generate_content(
    model="gemini-3.1-flash-lite",
    contents=prompt
)

answer = response.text;
print("\nAnswer: \n")
print(answer)


retrieved_metadata = results["metadatas"][0];

sources = set()
for metadata in retrieved_metadata:
    sources.add(metadata["source"])

print("\nSources: \n")
for source in sources:
    print(source)


