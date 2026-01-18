import pandas as pd

# Your skills
my_skills = ["python", "machine learning", "sql", "pandas"]

# Load job data
df = pd.read_csv("data/jobs.csv")

# Normalize text
df["Skills"] = df["Skills"].str.lower()

# Scoring + explanation
def score_and_explain(job_skills):
    matched = []
    for skill in my_skills:
        if skill in job_skills:
            matched.append(skill)
    return len(matched), ", ".join(matched)

# Apply function
df[["Match Score", "Matched Skills"]] = df["Skills"].apply(
    lambda x: pd.Series(score_and_explain(x))
)

# Sort results
df = df.sort_values(by="Match Score", ascending=False)

# Display
print("\nTOP JOB MATCHES:\n")
print(df[["Job Title", "Match Score", "Matched Skills"]])