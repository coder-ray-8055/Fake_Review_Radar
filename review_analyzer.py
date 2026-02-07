import pandas as pd

df = pd.read_csv("review.csv" , encoding="utf-8")

df = df.dropna(subset=["review_text"])

df["review_length"] = df["review_text"].apply(lambda x: len(x.split()))
df["Short_review"] = df["review_length"].apply(lambda x: 1 if x<3 else 0)
df["Extreme_rating"] = df["rating"].apply(lambda x: 1 if x in [1,5] else 0)

multi_review_count = df["user_id"].value_counts()
df["Multi_reviews"] = df["user_id"].apply(lambda x: 1 if multi_review_count[x] > 1 else 0)

df["fake_score"] = (
    df["Short_review"] +
    df["Extreme_rating"]*2 + 
    df["Multi_reviews"]*2
)

def label(score):
    if(score >= 5):
        return "Highly Suspicious"
    elif(score >= 3):
        return "Warning"
    else:
        return "Normal"
    
df["Risk_label"] = df["fake_score"].apply(label)

normal_review = df[df["Risk_label"] == "Normal"]
normal_review.to_csv("normal_review_report.csv" , index=False)

print("Analysis done , data saved to csv....")