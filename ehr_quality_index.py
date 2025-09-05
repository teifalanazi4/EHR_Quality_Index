
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/eh_records.csv")

def calculate_quality(row):
    score = 100
    score -= 10 * row.isnull().sum()
    if row.get("Age",0) > 120 or row.get("Age",0) < 0:
        score -= 15
    return max(score,0)

df["QualityScore"] = df.apply(calculate_quality, axis=1)
df.to_csv("data/eh_records_quality.csv", index=False)

plt.figure(figsize=(6,4))
plt.hist(df["QualityScore"], bins=range(0,110,10), color='skyblue', edgecolor='black')
plt.title("Distribution of EHR Quality Scores")
plt.xlabel("Quality Score")
plt.ylabel("Number of Records")
plt.savefig("images/quality_score_distribution.png")
plt.show()
print("تم حساب مؤشر الجودة وحفظ النتائج")
