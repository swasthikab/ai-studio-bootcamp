
import os
import asyncio
import pandas as pd
from dotenv import load_dotenv
from google import genai
from ragas.llms import llm_factory
from ragas.embeddings import GoogleEmbeddings
from ragas.metrics.collections import (
    Faithfulness,
    AnswerRelevancy,
    ContextPrecision
)
from ingest.hybrid_search import hybrid_search

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    raise ValueError("GEMINI_API_KEY is missing")

client = genai.Client(api_key=api_key)

judge = llm_factory(
    "gemini-3.8-flash",
    provider="google",
    client=client
)

embeddings = GoogleEmbeddings(
    client=client,
    model="gemini-embedding-001"
)

faithfulness = Faithfulness(llm=judge)
relevancy = AnswerRelevancy(llm=judge, embeddings=embeddings)
precision = ContextPrecision(llm=judge)

data = pd.read_csv("eval_results.csv").head(10)

scores = []

if os.path.exists("ragas_scores.csv") and os.path.getsize("ragas_scores.csv") > 0:
    try:
        scores = pd.read_csv("ragas_scores.csv").to_dict("records")
    except pd.errors.EmptyDataError:
        scores = []

completed = {item["question"] for item in scores}

async def main():
    for index, row in data.iterrows():

        if row["question"] in completed:
            print(f"Question {index + 1} already scored. Skipping.")
            continue

        print(f"\nScoring question {index + 1}/10")

        try:
            retrieved = hybrid_search(row["question"])
            contexts = [item["text"] for item in retrieved[:5]]

            if not contexts:
                contexts = ["No relevant context retrieved."]

            f = await faithfulness.ascore(
                user_input=row["question"],
                response=row["generated_answer"],
                retrieved_contexts=contexts
            )

            r = await relevancy.ascore(
                user_input=row["question"],
                response=row["generated_answer"]
            )

            p = await precision.ascore(
                user_input=row["question"],
                retrieved_contexts=contexts,
                reference=row["expected_answer"]
            )

            scores.append({
                "question": row["question"],
                "faithfulness": f.value,
                "answer_relevancy": r.value,
                "context_precision": p.value
            })

            pd.DataFrame(scores).to_csv("ragas_scores.csv", index=False)

            print("Faithfulness:", f.value)
            print("Answer relevancy:", r.value)
            print("Context precision:", p.value)

        except Exception as error:
            print("Scoring error:", error)

    if scores:
        result = pd.DataFrame(scores)
        print("\nFINAL AVERAGE SCORES")
        print(result[["faithfulness", "answer_relevancy", "context_precision"]].mean())

    print("\nSaved scores to ragas_scores.csv")
    print("Successfully scored:", len(scores), "questions")

if __name__ == "__main__":
    asyncio.run(main())
