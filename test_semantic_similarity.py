import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / "backend"))

from retriever import load_embedding_model
from sklearn.metrics.pairwise import cosine_similarity

model = load_embedding_model()

test_pairs = [
    ("Neural Networks", "Deep Learning"),
    ("Text Classification", "Natural Language Processing"),
    ("Image Recognition", "Computer Vision"),
    ("Predictive Modeling", "Machine Learning"),
    ("Python", "Java"),
    ("HTML", "AWS"),
    ("SQL", "Docker")
]

print("\nSEMANTIC SIMILARITY RESULTS")
print("-" * 60)

for skill1, skill2 in test_pairs:

    embeddings = model.encode([skill1, skill2])

    score = cosine_similarity(
        [embeddings[0]],
        [embeddings[1]]
    )[0][0]

    print(f"{skill1} <-> {skill2}: {score:.4f}")