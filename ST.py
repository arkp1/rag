from sentence_transformers import SentenceTransformer;

model = SentenceTransformer("all-MiniLM-L6-v2");

embeddings = model.encode([
    "I love dogs",
    "I like dogs",
    "I enjoy dogs",
    "The weather is nice today"
])


print(len(embeddings))
print(embeddings);