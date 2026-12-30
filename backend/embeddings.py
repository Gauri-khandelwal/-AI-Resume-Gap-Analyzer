from sentence_transformers import SentenceTransformer
from pdf_parser import extract_text
from chunker import create_chunks


# Load embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")


# Resume PDF
pdf_path = "data/resumes/sample_resume.pdf"


# Extract resume text
resume_text = extract_text(pdf_path)


# Create chunks
chunks = create_chunks(
    resume_text,
    chunk_size=100,
    overlap=20
)


# Create embeddings
embeddings = model.encode(chunks)


print("Number of chunks:", len(chunks))
print("Embedding shape:", embeddings.shape)
print("\nFirst chunk:")
print(chunks[0])

print("\nFirst embedding:")
print(embeddings[0])