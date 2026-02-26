import pandas as pd
from evaluator import final_score

df = pd.read_csv("data/examples.csv")

results = []

for _, row in df.iterrows():
    evaluation = final_score(row["question"], row["answer"])
    results.append(evaluation)

results_df = pd.DataFrame(results)
results_df.to_csv("data/results.csv", index=False)

print("Avaliação concluída!")