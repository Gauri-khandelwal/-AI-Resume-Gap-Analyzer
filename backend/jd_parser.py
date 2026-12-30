def extract_jd_text(file_path):
    with open(file_path, "r", encoding="utf-8") as file:
        text = file.read()

    return text


jd_path = "data/data/job_descriptions/sample_jd.txt"

jd_text = extract_jd_text(jd_path)

print("----- JOB DESCRIPTION -----")
print(jd_text)