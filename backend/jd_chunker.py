from jd_parser import extract_jd_text
from chunker import create_chunks

jd_path = "data/data/job_descriptions/sample_jd.txt"

jd_text = extract_jd_text(jd_path)

chunks = create_chunks(
    jd_text,
    chunk_size=50,
    overlap=10
)

print("Number of JD chunks:", len(chunks))

for chunk in chunks:
    print("\n----- JD CHUNK -----")
    print(chunk)